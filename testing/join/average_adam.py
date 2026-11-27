#!/usr/bin/env python3
# Averages AdamW states that grow-exp's WALDO_OPTIMIZER_OUT saved, for WALDO_OPTIMIZER_IN.
# usage: uv run --with mlx python3 average_adam.py <out.safetensors> <state.safetensors>...
import sys

import mlx.core as mx

out, sources = sys.argv[1], sys.argv[2:]
states = [mx.load(path) for path in sources]
keys = set(states[0])
if any(set(state) != keys for state in states):
    sys.exit("the states hold different parameters")
average = {}
for key in sorted(keys):
    values = [state[key] for state in states]
    average[key] = (sum(value.astype(mx.float32) for value in values) / len(values)).astype(values[0].dtype)
mx.save_safetensors(out, average)
print(f"{out}: {len(keys)} arrays averaged over {len(sources)} states")
