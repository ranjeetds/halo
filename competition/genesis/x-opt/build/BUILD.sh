#!/bin/sh
set -eu
package=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
export CARGO_HOME=/build/cargo RUSTUP_HOME=/build/rustup CARGO_TARGET_DIR=/build/independent-target
export RUSTFLAGS='-C target-cpu=x86-64 --remap-path-prefix=/native=genesis-native'
[ "$(uname -m)" = x86_64 ]
[ ! -e /build/tournament-source ]
mkdir -p "$CARGO_HOME/registry"
tar -xf "$package/crates-cache.tar" -C "$CARGO_HOME/registry"
tar -xzf "$package/sparse-index.tar.gz" -C "$CARGO_HOME/registry"
cp -a "$package/source" /build/tournament-source
cd /build/tournament-source
cargo +1.95.0 build --locked --offline --release
printf '%s  %s\n' 2453fe119d312dd7242e32d276ef9bb58a9f9ea5e0cfff16425e4e2a0a6fcaa1 "$CARGO_TARGET_DIR/release/libgenesis_token_buffer.so" | sha256sum -c -
