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
printf '%s  %s\n' e6bda84e9e11bee387e3e55c0141764f21b2627c0c2384aa540f34cf81c7bc69 "$CARGO_TARGET_DIR/release/libgenesis_token_buffer.so" | sha256sum -c -
