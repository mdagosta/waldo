# Upstream PR bodies

One body per PR, pasted whole into GitHub (`pbcopy < prs/<file>`). Titles live
here, not in the body files. gmk merged #48 on 2026-12-01 (main 4504189), which
brought #41, #42, #46 and #47 with it; they're closed. #49 is the one still open.

| PR | Branch | State | Title | Body |
|---|---|---|---|---|
| #41 | model-lineage | closed, in #48 | Model Lineage: keep model history as documents beside the records | [41-model-lineage.md](41-model-lineage.md) |
| #42 | model-merge | closed, in #48 | Model Merge: average models that share a common ancestor | [42-model-merge.md](42-model-merge.md) |
| #46 | corpus-slices | closed, in #48 | Corpus Slices: give each training a non-overlapping piece of one corpus | [46-corpus-slices.md](46-corpus-slices.md) |
| #47 | evaluation | closed, in #48 | Evaluation: Make held-out scoring independent of training | [47-evaluation.md](47-evaluation.md) |
| #49 | join-utils | open | Training Utilities: clock checkpoints, a live GPU throttle, batch chat and BPE exports | [49-join-utils.md](49-join-utils.md), vet: [49-join-utils-vet.md](49-join-utils-vet.md) |
| #48 | model-join | merged 12-01 | Model Join: distributed training through signed records | [48-model-join.md](48-model-join.md) |
