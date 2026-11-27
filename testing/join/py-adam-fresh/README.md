# py-adam-fresh: py-adam-carry's control, AdamW from zero

One round on [py-adam-src](../py-adam-src/README.md)'s merge, starting AdamW from zero as every round
does. [py-adam-carry](../py-adam-carry/README.md) runs the same round with py-adam-src's state; both are
seeded as `py-adam-arm`, so they train on the same bytes in the same order and hold out the same
records, and differ only in the optimizer's starting state.

## Launch

Pin py-adam-src's merge as `base:` (`testing/join/pin-base.sh <its published directory> run.yaml`),
publish `run.yaml` as `runs/py-adam-fresh/` (`/waldito py-adam-fresh`), then:

    WALDO=/Users/mdagosta/src/openwaldo/waldo-grow-exp/waldo WALDO_SEED_PLAN=py-adam-arm WALDO_GPU_THROTTLE=0.30 UV_OFFLINE=1 SAVE_MINUTES=10 caffeinate -s ~/src/openwaldo/waldo-waldito/waldito py-adam-fresh

About 40 minutes.

## Results

Merge `waldo-py-adam-fresh-r0000-merge-ed0ddd215035` in 38 minutes, held-out 0.7830 (each unit starting
at py-a 0.9897, py-b 0.7232, py-c 0.6534; these are py-adam-arm's records, so they compare only with
py-adam-carry's).

On the 42 shared windows: py-adam-src's merge, its base, 0.9317; this merge 0.9248 (-0.0069).

Each unit trains on exactly the batches py-adam-carry's does, so their training losses compare step by
step; TELEMETRY.csv's `progress` events hold them.
