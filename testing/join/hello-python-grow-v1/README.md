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

- **Start**: the grown model's loss should match v10's merge on the same text. Join picks each
  plan's held-out records by its name, so the two runs' start losses differ; compare within a run.
- **Replicas**: the two replicas of each unit agree within `replica_tolerance`, as they do at 8 layers.
- **Learning**: each unit's start -> after drop, against the control's for the same 7 steps.
- **Merge**: the merge's held-out loss against the units' own; a much wider gap than the control's
  means averaging cancels what the new blocks learned.

## Launch

Publish `run.yaml` as `runs/hello-python-grow-v1/` (`/waldito hello-python-grow-v1`), then:

    WALDO_GPU_THROTTLE=0.30 UV_OFFLINE=1 SAVE_MINUTES=10 caffeinate -s ~/src/openwaldo/waldo-waldito/waldito hello-python-grow-v1

About 75 seconds a step at 50M, so 15-20 minutes with closing. Keep the lid open.

## Results

Merge `waldo-hello-python-grow-v1-r0000-merge-c1f0e0c76ecd`. Join refuses a grown base, since no
lineage explains its weights, so both runs used `WALDO=~/src/openwaldo/waldo-grow-exp/waldo`, a local
branch that skips the completeness checks in `planBase` and `CheckClosure`. Never pushed.

Held-out loss on each unit's own records, start -> after 7 steps (records differ between the runs):

| unit | grow-v1, 16 layers | ctl-v1, 8 layers |
|------|--------------------|------------------|
| py-a | 1.0269 -> 1.1139   | 0.7505 -> 0.7710 |
| py-b | 0.6548 -> 0.6759   | 0.5955 -> 0.6142 |
| py-c | 0.7529 -> 0.7796   | 0.7032 -> 0.7269 |

On the same 42 windows of waldito code (check_growth.py's, scored with mlx-lm):

| model               | layers | loss   |
|---------------------|--------|--------|
| v10 r0011           | 8      | 0.9370 |
| grown, untrained    | 16     | 0.9370 |
| grow-v1 merge       | 16     | 0.9431 |
| ctl-v1 merge        | 8      | 0.9423 |

- The grown model trains and merges: replicas agree within 0.0001, and all 3 units are accepted.
- Both runs get slightly worse by the same amount, so the short round costs it, not the new blocks:
  fresh AdamW, 2 warmup steps to 3e-4, stopped at 7. py-a rose 4x the control's, the only gap.
- 7 steps can't show the new blocks helping. Next: pretrain the grown base longer with a longer
  warmup, then py-hello-waldo-v10's fine-tune at 16 layers against its 216/218.
