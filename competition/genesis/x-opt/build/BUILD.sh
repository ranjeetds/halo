#!/bin/sh
set -eu
package=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
export CARGO_HOME=/build/cargo RUSTUP_HOME=/build/rustup CARGO_TARGET_DIR=/build/independent-target
export RUSTFLAGS='-C target-cpu=x86-64 --remap-path-prefix=/native=genesis-native'
[ "$(uname -m)" = x86_64 ]
[ ! -e /build/combined ]
mkdir -p "$CARGO_HOME/registry"
tar -xf "$package/crates-cache.tar" -C "$CARGO_HOME/registry"
tar -xzf "$package/sparse-index.tar.gz" -C "$CARGO_HOME/registry"
cp -a "$package/source" /build/combined
cd /build/combined
cargo +1.95.0 build --locked --offline --release
printf '%s  %s\n' 9e57720f2ad2d25a62fe5dd101c50fa1a11208c25c2aec7b4a7e1e341bbf3bc4 "$CARGO_TARGET_DIR/release/libgenesis_token_buffer.so" | sha256sum -c -
