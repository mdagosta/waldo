# py-adam-bias: py-adam-fresh with AdamW's bias correction on

[py-adam-carry](../py-adam-carry/README.md) beat [py-adam-fresh](../py-adam-fresh/README.md) on shared
text, 0.9227 against 0.9248, with its lead largest at steps 11-30. MLX's AdamW leaves bias correction off,
so with join's betas (0.9, 0.95) a fresh optimizer's steps run 0.45x their intended size at step 1 and
about 1.1x over steps 15-30, settling by step 100. This round is py-adam-fresh's with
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

Merge `waldo-py-adam-bias-r0000-merge-87df0b93d523` in 59 minutes, held-out 0.7828 (fresh 0.7830,
carry 0.7801, from the same starts).

On the 42 shared windows: base 0.9317, fresh 0.9248, this merge 0.9241, carry 0.9227. Bias correction
recovers a third of carry's gain (0.0007 of 0.0021); the carried moments hold the rest.

Training loss per unit at steps 11-30, where carry's lead is largest (fresh / bias / carry):

| unit | fresh  | bias   | carry  |
|------|--------|--------|--------|
| py-a | 0.8504 | 0.8455 | 0.8335 |
| py-b | 0.7445 | 0.7398 | 0.7299 |
| py-c | 0.6417 | 0.6383 | 0.6299 |

Its losses differ from fresh's on the same batches, so the switch reached the trainer.
