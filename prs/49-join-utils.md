Two small training changes. The rest of this PR landed on main with #48, so this branch is now just these two commits on top of it.

## What changed

- **`bias_correction: true`** in a compose's training parameters makes MLX's AdamW apply bias correction, as PyTorch always does. PyTorch refuses `false`. Unset keeps MLX's current behavior.
- **`training.checkpoint-minutes` and `gpu.throttle` are checked whenever the config loads or saves**, not only by `waldo config set`: checkpoint minutes must be finite and above zero, and the throttle `0` or finite in `[0.01, 1]`. A hand-edited config with a bad value is refused. This answers your review here.

Your other point, a runtime identity without the interpreter's directories, went in with #48 as it was; I'm glad to change it if you'd like it another way.

## Verification

`gofmt -l .` is empty, and `./testing/all.sh` passes on macOS arm64 at 581bf41; the real MLX and Linux-only suites skip.

## Contracts

The `bias_correction` training parameter is documented in `docs/MODEL-COMPOSE.md`. No other format or command changes.

## DCO

- [x] Every commit includes a `Signed-off-by` trailer (`git commit --signoff`).
