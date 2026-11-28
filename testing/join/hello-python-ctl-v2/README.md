# hello-python-ctl-v2: hello-python-grow-v2's control

[hello-python-grow-v2](../hello-python-grow-v2/README.md)'s plan on
[hello-python-v10](../hello-python-v10/README.md)'s last merge at its own 8 layers: the same v10-sized
round, data and recipe, so the two runs differ only by the 8 new blocks. It runs on one identity with
one replica: grow-v2's replicas agreed, and this tests growth, not join, so the second copy of each
unit only cost time.

## Launch

Publish `run.yaml` as `runs/hello-python-ctl-v2/` (`/waldito hello-python-ctl-v2`), then:

    WALDO=/Users/mdagosta/src/openwaldo/waldo-grow-exp/waldo WALDO_GPU_THROTTLE=0.30 UV_OFFLINE=1 SAVE_MINUTES=10 caffeinate -s ~/src/openwaldo/waldo-waldito/waldito hello-python-ctl-v2

The same binary as grow-v2. Three units in a row on one trainer with the whole 0.30: about 1h15.

## Results
Merge `waldo-hello-python-ctl-v2-r0000-merge-ed85745782fb` in 38 minutes: each unit ran its 199 steps in
~11.5 minutes at ~8,900 tokens/s, peaking at 8.2 GiB. The summary prints `None` for each unit's loss
after the round, with one replica; the merge's held-out loss is 0.7243 and the gate passed.

On the 42 shared windows: v10 r0011 0.9370, this merge 0.9316, grow-v2's 0.9365.

- The same round took 8 layers 0.0054 lower and 16 layers only 0.0005: at this size, the grown model
  learns less per round than the one it grew from.
- One trainer with the whole 0.30 ran ~7x faster per token than each of three at 0.10 (ctl-v1's ~1,250
  tokens/s), more than the 3x budget explains.
