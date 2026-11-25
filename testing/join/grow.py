#!/usr/bin/env python3
# Copyright (c) 2026 OpenWALDO Project contributors
# Copyright (c) 2026 CtrlIQ, Inc.
# Copyright (c) 2026 Gregory M. Kurtzer
# SPDX-License-Identifier: Apache-2.0
"""
Grows a published merge deeper without changing what it computes:

  uv run -q --with mlx python3 -I grow.py <merge directory> <new directory> --layers 16 [--seed 0]

After each decoder block it inserts new blocks whose output projections (o_proj, down_proj) are
zero, so each adds exactly nothing until training moves them. Their other weights start as WALDO
initializes a model: normal(0, 0.02), norms 1. The new package keeps the tokenizer, attribution
and Hugging Face files, drops the files that describe the parent's weights (BOMs, closure,
lineage, join round, provenance), and adds GROWTH.json, naming the parent and the method.
check_growth.py checks that the grown model computes exactly what its parent does.
"""
import argparse
import hashlib
import json
import pathlib
import shutil

import mlx.core as mx

# Still true of grown weights: the tokenizer, how to load them, and the training data's obligations.
KEEP = ["architecture.py", "ATTRIBUTION.md", "chat_template.jinja", "generation_config.json", "openwaldo_tokenizer.json",
        "special_tokens_map.json", "tokenization_openwaldo.py", "tokenizer_config.json"]
METHOD = "interleaved-zero-output-blocks-v1"


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def new_block(template, key):
    """One decoder block shaped like template: norms 1, output projections 0, the rest normal(0, 0.02)."""
    block = {}
    for name in sorted(template):
        value = template[name]
        if name.endswith("layernorm.weight"):
            block[name] = mx.ones(value.shape, dtype=value.dtype)
        elif name in ("self_attn.o_proj.weight", "mlp.down_proj.weight"):
            block[name] = mx.zeros(value.shape, dtype=value.dtype)
        else:
            key, sub = mx.random.split(key)
            block[name] = (mx.random.normal(value.shape, key=sub) * 0.02).astype(value.dtype)
    return block, key


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("parent", type=pathlib.Path)
    parser.add_argument("grown", type=pathlib.Path)
    parser.add_argument("--layers", type=int, required=True)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    config = json.loads((args.parent / "config.json").read_text())
    old = config["num_hidden_layers"]
    if args.layers <= old or args.layers % old:
        parser.error(f"--layers must be a multiple of the parent's {old} layers, and larger")
    if args.grown.exists():
        parser.error(f"{args.grown} already exists")

    weights, metadata = mx.load(str(args.parent / "model.safetensors"), return_metadata=True)
    blocks = [{} for _ in range(old)]
    grown = {}
    for name, value in weights.items():
        if name.startswith("model.layers."):
            index, rest = name[len("model.layers."):].split(".", 1)
            blocks[int(index)][rest] = value
        else:
            grown[name] = value

    # Parent block i becomes block i*factor, followed by factor-1 new blocks.
    factor, key = args.layers // old, mx.random.key(args.seed)
    for index, block in enumerate(blocks):
        for offset in range(factor):
            if offset:
                block, key = new_block(blocks[index], key)
            for rest, value in block.items():
                grown[f"model.layers.{index * factor + offset}.{rest}"] = value

    parent_sha256 = sha256(args.parent / "model.safetensors")
    args.grown.mkdir(parents=True)
    for name in KEEP:
        if (args.parent / name).exists():
            shutil.copy2(args.parent / name, args.grown / name)
    config["num_hidden_layers"] = args.layers
    (args.grown / "config.json").write_text(json.dumps(config, indent=2, sort_keys=True) + "\n")
    metadata = {**metadata, "grown_by": "waldito grow.py", "growth_method": METHOD, "grown_from_sha256": parent_sha256}
    mx.save_safetensors(str(args.grown / "model.safetensors"), grown, metadata=metadata)

    growth = {
        "kind": "waldito-growth", "schema": 1, "method": METHOD,
        "parent": {"model": args.parent.name, "model_sha256": parent_sha256, "config_sha256": sha256(args.parent / "config.json")},
        "layers": {"from": old, "to": args.layers, "new": [i for i in range(args.layers) if i % factor]},
        "initialization": {"norms": 1, "o_proj": 0, "down_proj": 0, "other": "normal(0, 0.02)"},
        "seed": args.seed, "mlx": mx.__version__,
        "model_sha256": sha256(args.grown / "model.safetensors"),
    }
    (args.grown / "GROWTH.json").write_text(json.dumps(growth, indent=2) + "\n")
    count = sum(value.size for value in grown.values())
    print(f"grew {args.parent.name}: {old} -> {args.layers} layers, {count / 1e6:.1f}M parameters, in {args.grown}")


if __name__ == "__main__":
    main()
