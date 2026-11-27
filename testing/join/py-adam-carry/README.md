# py-adam-carry: one round with AdamW carried over

[py-adam-fresh](../py-adam-fresh/README.md)'s round, starting AdamW from
[py-adam-src](../py-adam-src/README.md)'s three units' final states, averaged. The warmup stays at 20
steps, so the optimizer's state is the only difference.

## What to look for

- **Shared text**: the merge's loss on check_growth.py's 42 windows, against py-adam-fresh's.
- **Held-out**: each unit's start -> after, against py-adam-fresh's; seeded alike, they compare.
- **The jolt**: the first steps' training loss in each unit's TELEMETRY.csv, against py-adam-fresh's.

## Launch

Pin py-adam-src's merge as `base:` (`testing/join/pin-base.sh <its published directory> run.yaml`),
publish `run.yaml` as `runs/py-adam-carry/` (`/waldito py-adam-carry`), then:

    WALDO=/Users/mdagosta/src/openwaldo/waldo-grow-exp/waldo WALDO_SEED_PLAN=py-adam-arm WALDO_OPTIMIZER_IN=~/.waldo/join/local/adam/py-adam-src.safetensors WALDO_GPU_THROTTLE=0.30 UV_OFFLINE=1 SAVE_MINUTES=10 caffeinate -s ~/src/openwaldo/waldo-waldito/waldito py-adam-carry

About 40 minutes.

## Results

