# hello-python-grow-v1: does a grown model train and merge?

[hello-python-v10](../hello-python-v10/README.md)'s last merge, `r0011-merge-f0398167086c`, grown from
8 to 16 layers (25M to 50.5M parameters) by [grow.py](../grow.py): after each block, a new one whose
output projections start at zero, so the grown model computes exactly what v10's did.
[check_growth.py](../check_growth.py) confirmed that with mlx-lm's Llama: identical logits on 42
windows of Python v10 never saw, and a control that moves them once a new block is nonzero.

This is a short test, not a verdict: one pretraining round of 7 steps per unit (200K bytes) on v10's
data and recipe, 32 held-out records instead of 128 so closing stays short, and a gate that always
passes so the launcher prints the merge's held-out loss. Its control,
[hello-python-ctl-v1](../hello-python-ctl-v1/README.md), runs the same round on v10's merge at 8 layers.

The grown package keeps v10's tokenizer and ATTRIBUTION.md and drops the parent's BOMs, lineage and
provenance, which pin the old weights. `GROWTH.json` names the parent by hash instead, so this
model's lineage starts here, with a pointer back.

## What to look for

- **Start**: each unit's held-out loss at the round's start should match the control's exactly.
- **Replicas**: the two replicas of each unit agree within `replica_tolerance`, as they do at 8 layers.
- **Learning**: each unit's start -> after drop, against the control's for the same 7 steps.
- **Merge**: the merge's held-out loss against the units' own; a much wider gap than the control's
  means averaging cancels what the new blocks learned.

## Launch

Publish `run.yaml` as `runs/hello-python-grow-v1/` (`/waldito hello-python-grow-v1`), then:

    WALDO_GPU_THROTTLE=0.30 UV_OFFLINE=1 SAVE_MINUTES=10 caffeinate -s ~/src/openwaldo/waldo-waldito/waldito hello-python-grow-v1

About 75 seconds a step at 50M, so 15-20 minutes with closing. Keep the lid open.

## Results
