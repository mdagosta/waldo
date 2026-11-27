# py-adam-bias: py-adam-fresh with AdamW's bias correction on

[py-adam-carry](../py-adam-carry/README.md) beat [py-adam-fresh](../py-adam-fresh/README.md) on shared
text, 0.9227 against 0.9248, with its lead largest at steps 11-30. MLX's AdamW leaves bias correction off,
so a fresh optimizer's first steps run about 3x the intended rate. This round is py-adam-fresh's with
bias correction on and AdamW still from zero, seeded as `py-adam-arm` like both, so the same batches.

- Close to 0.9227: carry's gain was the early steps, and one optimizer setting gets it.
- Close to 0.9248: carried moments hold more than that, and keeping them between rounds is worth designing.

## What to look for

- **Shared text**: the merge's loss on check_growth.py's 42 windows, against fresh's 0.9248 and carry's 0.9227.
- **Held-out**: against fresh's 0.7830 and carry's 0.7801; seeded alike, they compare.
- **The jolt**: steps 11-30 in each unit's TELEMETRY.csv, against both arms.

## Launch

The pin is py-adam-src's merge, as in both arms. Publish `run.yaml` as `runs/py-adam-bias/`
(`/waldito py-adam-bias`), then:

    WALDO=/Users/mdagosta/src/openwaldo/waldo-grow-exp/waldo WALDO_SEED_PLAN=py-adam-arm WALDO_ADAM_BIAS_CORRECTION=1 WALDO_GPU_THROTTLE=0.30 UV_OFFLINE=1 SAVE_MINUTES=10 caffeinate -s ~/src/openwaldo/waldo-waldito/waldito py-adam-bias

About 40 minutes unthrottled; py-adam-carry took 1h40m under the thermostat.

## Results
