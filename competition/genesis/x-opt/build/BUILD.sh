#!/bin/sh
set -eu
package=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
export CARGO_HOME=/build/cargo RUSTUP_HOME=/build/rustup CARGO_TARGET_DIR=/build/independent-target
export RUSTFLAGS='-C target-cpu=x86-64 --remap-path-prefix=/native=genesis-native'
[ "$(uname -m)" = x86_64 ]
[ ! -e /build/exact-source ]
mkdir -p "$CARGO_HOME/registry"
tar -xf "$package/crates-cache.tar" -C "$CARGO_HOME/registry"
tar -xzf "$package/sparse-index.tar.gz" -C "$CARGO_HOME/registry"
cp -a "$package/source" /build/exact-source
cd /build/exact-source
cargo +1.95.0 build --locked --offline --release
printf '%s  %s\n' 7a366969a11349b97b4d41ca868330f26ed1534055762a177fbb0805ddce40bf "$CARGO_TARGET_DIR/release/libgenesis_token_buffer.so" | sha256sum -c -
