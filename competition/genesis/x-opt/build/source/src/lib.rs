//! Independent Arrow-to-token arena. HF tokenizers supplies the exact encoding.
//! ABI buffers are immutable, properly aligned and live for the call.
use std::ffi::{c_char, CStr};
use std::panic::catch_unwind;
use std::{ptr, slice};
use tokenizers::Tokenizer;

pub struct Output {
    values: Vec<u32>,
    offsets: Vec<i32>,
    rows: Vec<i32>,
}

/// Return an owned tokenizer, or null for unsupported/unreadable snapshots.
#[no_mangle]
pub unsafe extern "C" fn open_tokenizer(path: *const c_char, split_special: bool) -> *mut Tokenizer {
    catch_unwind(|| {
        let path = CStr::from_ptr(path).to_str().ok()?;
        let mut tokenizer = Tokenizer::from_file(path).ok()?;
        tokenizer.with_padding(None);
        tokenizer.with_truncation(None).ok()?;
        tokenizer.set_encode_special_tokens(split_special);
        Some(Box::into_raw(Box::new(tokenizer)))
    })
    .ok()
    .flatten()
    .unwrap_or(ptr::null_mut())
}

#[no_mangle]
pub unsafe extern "C" fn close_tokenizer(tokenizer: *mut Tokenizer) {
    if !tokenizer.is_null() {
        drop(Box::from_raw(tokenizer));
    }
}

fn view<T>(ptr: *const T, len: usize) -> &'static [T] {
    if len == 0 {
        &[]
    } else {
        // Caller provides Arrow buffer ownership and bounds throughout the call.
        unsafe { slice::from_raw_parts(ptr, len) }
    }
}

/// Arrow UTF-8 with int32 offsets. Offsets and validity remain unsliced.
/// cap and eos use -1 to disable truncation and EOS respectively.
#[no_mangle]
pub unsafe extern "C" fn tokenize(
    tokenizer: *const Tokenizer,
    offsets: *const i32,
    offset_count: usize,
    values: *const u8,
    bytes: usize,
    valid: *const u8,
    valid_bytes: usize,
    start: usize,
    count: usize,
    cap: i32,
    eos: i32,
    ids_only: bool,
) -> *mut Output {
    catch_unwind(|| {
        let tokenizer = tokenizer.as_ref()?;
        let end = start.checked_add(count)?;
        if end >= offset_count {
            return None;
        }
        let offsets = view(offsets, offset_count);
        let values = view(values, bytes);
        let valid = view(valid, valid_bytes);
        let mut result = Output {
            values: Vec::new(),
            offsets: vec![0],
            rows: Vec::new(),
        };
        for row in start..end {
            if !valid.is_empty() && valid.get(row / 8)? & (1 << (row % 8)) == 0 {
                continue;
            }
            let from = usize::try_from(offsets[row]).ok()?;
            let to = usize::try_from(offsets[row + 1]).ok()?;
            if from == to {
                continue;
            }
            let text = std::str::from_utf8(values.get(from..to)?).ok()?;
            if ids_only {
                let from = result.values.len();
                tokenizer.extend_raw_bpe_ids(text, &mut result.values).ok()?;
                if cap >= 0 {
                    result.values.truncate(from + (result.values.len() - from).min(cap as usize));
                }
                if result.values.len() == from && eos < 0 {
                    continue;
                }
                if result.values[from..].iter().any(|&id| id > i32::MAX as u32) {
                    return None;
                }
                if eos >= 0 {
                    result.values.push(eos as u32);
                }
                result.offsets.push(i32::try_from(result.values.len()).ok()?);
                result.rows.push(i32::try_from(row - start).ok()?);
                continue;
            }
            let encoding = tokenizer.encode_fast(text, false).ok()?;
            let ids = encoding.get_ids();
            let ids = if cap < 0 {
                ids
            } else {
                &ids[..ids.len().min(cap as usize)]
            };
            if ids.is_empty() && eos < 0 {
                continue;
            }
            if ids.iter().any(|&id| id > i32::MAX as u32) {
                return None;
            }
            result.values.extend_from_slice(ids);
            if eos >= 0 {
                result.values.push(eos as u32);
            }
            result.offsets.push(i32::try_from(result.values.len()).ok()?);
            result.rows.push(i32::try_from(row - start).ok()?);
        }
        Some(Box::into_raw(Box::new(result)))
    })
    .ok()
    .flatten()
    .unwrap_or(ptr::null_mut())
}

#[no_mangle]
pub unsafe extern "C" fn offsets_ptr(output: *const Output) -> *const i32 {
    (*output).offsets.as_ptr()
}
#[no_mangle]
pub unsafe extern "C" fn values_ptr(output: *const Output) -> *const u32 {
    (*output).values.as_ptr()
}
#[no_mangle]
pub unsafe extern "C" fn rows_ptr(output: *const Output) -> *const i32 {
    (*output).rows.as_ptr()
}
#[no_mangle]
pub unsafe extern "C" fn value_count(output: *const Output) -> usize {
    (*output).values.len()
}
#[no_mangle]
pub unsafe extern "C" fn row_count(output: *const Output) -> usize {
    (*output).rows.len()
}
#[no_mangle]
pub unsafe extern "C" fn free_output(output: *mut Output) {
    if !output.is_null() {
        drop(Box::from_raw(output));
    }
}

#[no_mangle]
pub extern "C" fn genesis_token_buffer_abi() -> u32 {
    1
}

/// Return an owned tokenizer from an exact in-memory stock backend snapshot.
///
/// # Safety
/// `json` must point to `bytes` valid readable bytes throughout the call.
#[no_mangle]
pub unsafe extern "C" fn open_tokenizer_bytes(
    json: *const u8,
    bytes: usize,
    split_special: bool,
) -> *mut Tokenizer {
    if json.is_null() || bytes == 0 || bytes > isize::MAX as usize {
        return ptr::null_mut();
    }
    catch_unwind(|| {
        let mut tokenizer = Tokenizer::from_bytes(slice::from_raw_parts(json, bytes)).ok()?;
        tokenizer.with_padding(None);
        tokenizer.with_truncation(None).ok()?;
        tokenizer.set_encode_special_tokens(split_special);
        Some(Box::into_raw(Box::new(tokenizer)))
    })
    .ok()
    .flatten()
    .unwrap_or(ptr::null_mut())
}
