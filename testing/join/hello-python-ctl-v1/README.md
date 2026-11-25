# hello-python-ctl-v1: hello-python-grow-v1's control

[hello-python-grow-v1](../hello-python-grow-v1/README.md)'s plan on
[hello-python-v10](../hello-python-v10/README.md)'s last merge at its own 8 layers: the same 7-step
round, data, recipe and held-out records, so the two runs differ only by the 8 new blocks.

## Launch

Publish `run.yaml` as `runs/hello-python-ctl-v1/` (`/waldito hello-python-ctl-v1`), then:

    WALDO_GPU_THROTTLE=0.30 UV_OFFLINE=1 SAVE_MINUTES=10 caffeinate -s ~/src/openwaldo/waldo-waldito/waldito hello-python-ctl-v1

About half of hello-python-grow-v1's time, around 10 minutes.

## Results

Merge `waldo-hello-python-ctl-v1-r0000-merge-804d091f6efa`, 13 minutes. Every unit's held-out loss
rose (py-a 0.7505 -> 0.7710, py-b 0.5955 -> 0.6142, py-c 0.7032 -> 0.7269), and on the shared windows
the merge went from v10's 0.9370 to 0.9423, against grow-v1's 0.9431. The 7-step round costs both
about the same; see [hello-python-grow-v1](../hello-python-grow-v1/README.md#results).
