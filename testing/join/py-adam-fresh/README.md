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

