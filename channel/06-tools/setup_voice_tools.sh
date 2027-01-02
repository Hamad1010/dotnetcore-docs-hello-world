#!/bin/bash
# Builds the noise and room remover of the premium voice: DeepFilterNet 3 (Hendrik Schröter and others, MIT or Apache 2.0),
# from its source, into ~/.cache/channel-voice/deep-filter. Needs git and Rust (cargo); about 4 minutes, once per machine.
# Without it premium_voice.py still works, with RNNoise in its place.
set -e
out="$HOME/.cache/channel-voice"
[ -x "$out/deep-filter" ] && { echo "already there: $out/deep-filter"; exit 0; }
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
GIT_LFS_SKIP_SMUDGE=1 git clone -q --depth 1 https://github.com/Rikorose/DeepFilterNet "$work/df"
(cd "$work/df" && cargo build --release -p deep_filter --bin deep-filter --features "bin,tract,wav-utils,transforms")
mkdir -p "$out" && cp "$work/df/target/release/deep-filter" "$out/"
pip install -q scipy
echo "ready: $out/deep-filter"
