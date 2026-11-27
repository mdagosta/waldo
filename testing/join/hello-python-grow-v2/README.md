# hello-python-grow-v2: does a grown model pay off in a full round?

[hello-python-grow-v1](../hello-python-grow-v1/README.md) showed the grown model trains and merges, and
that 7 steps after a 2-step warmup cost the grown and the 8-layer model the same. This gives the same
untrained grown base, `hello-python-v10-r0011-grow16`, one round the size of
[hello-python-v10](../hello-python-v10/README.md)'s: 6.5M bytes per unit, ~199 steps, with v10's
20-step warmup and 128 held-out records. Its control,
[hello-python-ctl-v2](../hello-python-ctl-v2/README.md), runs the same round on v10's merge at 8 layers.

Join refuses a grown base, since no lineage explains its weights, so this launches with
`WALDO=~/src/openwaldo/waldo-grow-exp/waldo`, the local branch that skips those checks. Never pushed.

## What to look for

- **Shared text**: the merge's loss on check_growth.py's 42 windows, against v10's 0.9370 and
  ctl-v2's. Held-out losses compare only within a run: join picks each plan's records by its name.
- **Learning**: each unit's start -> after drop, against ctl-v2's.
- **Merge**: the merge's held-out loss against the units' own.

## Launch

Publish `run.yaml` as `runs/hello-python-grow-v2/` (`/waldito hello-python-grow-v2`), then:

    WALDO=/Users/mdagosta/src/openwaldo/waldo-grow-exp/waldo WALDO_GPU_THROTTLE=0.30 UV_OFFLINE=1 SAVE_MINUTES=10 caffeinate -s ~/src/openwaldo/waldo-waldito/waldito hello-python-grow-v2

v10's rounds took 2h15-2h30 at 8 layers, so about 4.5-5h at 16. Keep the lid open.

## Results
Merge `waldo-hello-python-grow-v2-r0000-merge-e8a40410ab66`, with `WALDO=grow-exp`, in 9h15m (part of it
with Colima's VM running and the Mac swapping; 16-layer trainers peak at ~14 GiB each).

| unit | start | after |
|---|---|---|
| py-a | 0.7610 | 0.7417 |
| py-b | 0.6943 | 0.6816 |
| py-c | 0.6707 | 0.6605 |

The merge's held-out loss is 0.7040; the gate (at most 1.4) passed.

On the 42 shared windows: v10 r0011 0.9370, the grown model before training 0.9370, this merge 0.9365.

- A full round with a 20-step warmup gets past the fresh optimizer's jolt that cost grow-v1 0.006, and
  ends slightly below where it started.
- Whether 16 layers beat 8 needs [hello-python-ctl-v2](../hello-python-ctl-v2/README.md)'s number on the
  same windows.
