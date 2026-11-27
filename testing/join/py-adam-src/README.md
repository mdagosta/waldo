# py-adam-src: does carrying AdamW's state into the next round help? The state.

Every join round starts AdamW from zero, and MLX's AdamW has no bias correction, so its first steps
from zero are about 3x the learning rate. This and [py-adam-fresh](../py-adam-fresh/README.md) and
[py-adam-carry](../py-adam-carry/README.md) test what carrying the state over would buy, before any
format or lineage work. All three run on grow-exp, the local branch that adds:

- `WALDO_OPTIMIZER_OUT=<dir>`: the MLX worker saves its final AdamW state there, one file per unit.
- `WALDO_OPTIMIZER_IN=<file>`: the worker starts AdamW from that state instead of zero.
- `WALDO_SEED_PLAN=<name>`: join seeds data and held-out choices from that name, not the plan's.

This is [hello-python-ctl-v2](../hello-python-ctl-v2/README.md)'s plan under a new name, seeded as
ctl-v2. If training is deterministic, its units' weights match ctl-v2's, and its merge is ctl-v2's.

## Launch

Publish `run.yaml` as `runs/py-adam-src/` (`/waldito py-adam-src`), then:

    WALDO=/Users/mdagosta/src/openwaldo/waldo-grow-exp/waldo WALDO_SEED_PLAN=hello-python-ctl-v2 WALDO_OPTIMIZER_OUT=~/.waldo/join/local/adam/py-adam-src WALDO_GPU_THROTTLE=0.30 UV_OFFLINE=1 SAVE_MINUTES=10 caffeinate -s ~/src/openwaldo/waldo-waldito/waldito py-adam-src

About 40 minutes. Then average the three states for py-adam-carry:

    UV_OFFLINE=1 uv run -q --with mlx python3 average_adam.py ~/.waldo/join/local/adam/py-adam-src.safetensors ~/.waldo/join/local/adam/py-adam-src/*.safetensors

## Results

