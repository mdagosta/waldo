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

About 40 minutes unthrottled; the thermostat, fixed just before this run, made it 1h40m.

## Results

Merge `waldo-py-adam-carry-r0000-merge-2e55da7534da` in 1h40m (the thermostat held the trainer near
0.10 instead of 0.30; that adds idle time, not different math), held-out 0.7801 against py-adam-fresh's
0.7830, from the same starts.

On the 42 shared windows: base 0.9317, py-adam-fresh 0.9248 (-0.0069), this merge 0.9227 (-0.0090).
Carrying the state bought about 30% more gain from the same batches, twenty times the 0.0001 noise floor.

Training loss per unit, the same batches in both arms (fresh -> carry):

| steps   | py-a            | py-b            | py-c            |
|---------|------------------|------------------|------------------|
| 1-10    | 0.9073 -> 0.9080 | 0.6181 -> 0.6185 | 0.6459 -> 0.6453 |
| 11-30   | 0.8504 -> 0.8335 | 0.7445 -> 0.7299 | 0.6417 -> 0.6299 |
| 31-100  | 0.9392 -> 0.9361 | 0.7196 -> 0.7136 | 0.6844 -> 0.6798 |
| 101-199 | 0.8213 -> 0.8210 | 0.7042 -> 0.7027 | 0.6584 -> 0.6566 |

That fits the jolt: steps 11-30, as the warmup reaches full rate, are where a fresh AdamW, its
variance still near zero, takes its oversized steps. Carry leads there by 0.012-0.017 and keeps a
shrinking lead to the end. The learning-rate schedule follows the trainer's step, not the optimizer's,
so the carried state changed only AdamW's moments.
