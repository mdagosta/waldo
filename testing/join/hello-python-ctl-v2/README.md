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
