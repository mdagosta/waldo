#!/usr/bin/env python3
# Copyright (c) 2026 OpenWALDO Project contributors
# Copyright (c) 2026 CtrlIQ, Inc.
# Copyright (c) 2026 Gregory M. Kurtzer
# SPDX-License-Identifier: Apache-2.0
"""
Checks that a grown model computes exactly what its parent does, with mlx-lm's Llama, not WALDO's:

  uv run -q --with mlx-lm python3 -I check_growth.py <parent directory> <grown directory> <text file>...

Feeds both models the same 1024-byte windows of each text file and compares every logit, then the
mean loss. As a control, it gives one new block a nonzero output projection and checks the logits
move, which shows the new blocks are on the forward path and not skipped.
"""
import argparse
import json
import pathlib
import sys

import mlx.core as mx
import mlx.nn as nn
from mlx_lm.utils import load_model

BYTE_OFFSET, BOS, CONTEXT = 3, 1, 1024


def windows(paths):
    ids = []
    for path in paths:
        ids += [BOS] + [byte + BYTE_OFFSET for byte in pathlib.Path(path).read_bytes()]
    rows = [ids[start:start + CONTEXT] for start in range(0, len(ids) - CONTEXT + 1, CONTEXT)]
    return mx.array(rows)


def loss(logits, tokens):
    return nn.losses.cross_entropy(logits[:, :-1].astype(mx.float32), tokens[:, 1:], reduction="mean").item()


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("parent", type=pathlib.Path)
    parser.add_argument("grown", type=pathlib.Path)
    parser.add_argument("text", nargs="+")
    args = parser.parse_args()

    tokens = windows(args.text)
    parent, _ = load_model(args.parent)
    grown, _ = load_model(args.grown)
    new = json.loads((args.grown / "GROWTH.json").read_text())["layers"]["new"]
    print(f"layers: parent {len(parent.model.layers)}, grown {len(grown.model.layers)}; tokens: {tokens.size} in {tokens.shape[0]} windows")

    before, after = parent(tokens), grown(tokens)
    mx.eval(before, after)
    equal = mx.array_equal(before, after).item()
    difference = mx.abs(before.astype(mx.float32) - after.astype(mx.float32)).max().item()
    print(f"logits identical: {equal} (largest difference {difference:g}, dtype {after.dtype})")
    print(f"loss: parent {loss(before, tokens):.6f}, grown {loss(after, tokens):.6f}")

    projection = grown.model.layers[new[0]].self_attn.o_proj
    projection.weight = (mx.random.normal(projection.weight.shape, key=mx.random.key(1)) * 0.02).astype(projection.weight.dtype)
    control = grown(tokens)
    moved = mx.abs(control.astype(mx.float32) - before.astype(mx.float32)).max().item()
    print(f"control, block {new[0]} o_proj made nonzero: logits move by up to {moved:g}, loss {loss(control, tokens):.6f}")
    sys.exit(0 if equal and moved > 0 else 1)


if __name__ == "__main__":
    main()
