# TODO

Work found while running joins on one Mac, newest first. WALDITO.md is the network plan; this is
the backlog. Each item says where it would land.

## Before the relay goes public (waldo-join, found 2026-12-02)

relay-live-v1 ran clean through the App (16 records, 7 Verified commits, 4 claim races). These are
from the vet of 2179b90; none matters while the relay listens on 127.0.0.1 with our own keys.

- **Rotate the App key.** `~/.waldo/relay/spike.pem` lived on the Mac and in session files: make a
  fresh key on the mdagosta.com server, delete the old one in the App's settings, keep a 1Password backup.
- **Paths that differ only by case** (`claims/U00-1.yaml` beside `u00-1.yaml`): a valid identity can
  jam every Mac clone's pull. Refuse a path that case-folds onto another in the repo or the queue.
- **`\d` takes non-ASCII digits** (`round-٠٠٠٠`), in relay.py and git-remote-relay: use `[0-9]`.
- **One slow client blocks everyone:** `ThreadingHTTPServer` and a handler timeout, or a buffering proxy.
- **A 409 commits at once,** skipping the interval and the backoff: rate-limit those flushes too.
- **One bad batch stalls the queue** while re-sends keep getting 201: cap a batch, split a failing one.
- **Fetch before the path check** lets junk POSTs cost a GitHub fetch under the lock; check first.
- **Malformed bodies:** a bad Content-Length drops the connection; non-string fields get 503, not 400.
- **The relay's state dir** doesn't check its clone is the same repo as `--url`: refuse a mismatch.
- **`.git` on a clone URL** makes every push a 404: the helper should drop it from the relay URL.
- **PyYAML reads `yes`, `0123` or a date** differently from join's Go YAML: parse names as strings.
- **The helper prints the relay's error as given:** strip newlines so it can't forge `ok`.
- **The README still says `git config --global …pushInsteadOf`:** waldo-join routes per process
  (`GIT_CONFIG_*`), so no contributor should touch global git config; drop it from the README.
- **A newcomer whose Python already has MLX gets "no training runtime"** (bob in a fresh HOME,
  2026-12-03): with no uv-managed Python, `uv run --with mlx` picks Homebrew's 3.14, finds mlx in it
  ("Base environment satisfies requirements"), builds no env and puts nothing on PATH, so waldo's probe
  hits /usr/bin/python3. waldo-join should put that interpreter's bin on PATH, or force an env.
- **A fresh home has no index** and waldo-join stops at "waldo isn't ready … .waldo/index: no such
  file": run `waldo index pull` for the newcomer (it sets up the managed checkout) or say to.
- **waldo-join's YAML subset reads a flow list on the line after its key as `{}`** (relay-live-v1's
  `units:` style). Harmless today (waldo-join doesn't use units; waldo reads the file), wrong if it ever does.
- **A closer's merge reads "Error: the runs repo did not accept this merge"** through the relay
  (py-hello-live-1, bob, 2026-12-03), then lands on waldo-join's retry. Likely join's push loop: the
  helper never says ok, so pull --rebase sees its own still-queued claims as displaced and stands down.
  Harmless but alarming; make the helper's accepted-but-queued case not look like a loss.
- **waldo-join's own lines (get ready, store sync, thermostat) go only to the terminal;** the
  log at `~/.waldo/join/logs/<identity>.log` holds only join's output. Write both to the log.
- **The thermostat throttles a cool Mac** (bob, py-hello-live-1): 0.17 -> 0.04 at 39-40C with the fan
  at 0, then climbs back 0.01 a minute; its first line already said 0.17 against a 0.25 budget. It also
  took macmon readings of 6C as real. Check the target temperature, drop impossible readings. Two
  identities on one Mac run two thermostats on the same reading (alice cut 0.23 -> 0.11 at 45C too).
- **Train only on AC power.** Before each pass, check `pmset -g ps` ("Now drawing from 'AC Power'");
  on battery start no pass, say "on battery; waiting for power" once, recheck each minute, hold the
  thermostat. A running pass finishes. A Mac with no battery reports AC. `caffeinate -s` needs AC too.
- **Joining mid-run restarts the run** (records pin the run file, identities included): runs in
  segments chained by `base:`, sign-ups for the next one (ADR 0003); upstream later, identities
  outside the pin.

## waldo-join, after the UI live check (2026-12-04)

- **The thermostat's rule (waldo-join ADR 0005, proposed):** cut when the fan comes on (above its
  rest speed, not above 0: a Mac mini's spins at idle), learn that temperature as the ceiling, in
  memory per process; hold at the ceiling; climb below it, slower near it; HOT halves even with the
  fan at rest (a MacBook Air has none). Build it once the per-minute `thermostat:` log lines from
  overnight runs give the default ceiling, margins, HOT and climb steps.
- **ADR 0004, segments roll themselves:** signed join requests, the relay writing the next
  segment under a signed series plan, every reader re-deriving it. Drafted; build after the Mac's
  self-update test. Open, for later:
  - identities carry forward; drop idle ones over time (after N segments without a record?);
  - whether the organizer is a key of its own or one of the series' identities.
- **Corpora reach contributors (finding 7d):** run files name absolute paths in the organizer's
  index; a real second machine has none. The managed index, or the store by BOM. Before the relay
  goes public.
- **A narrow screen cuts the merged line's loss change;** wrap merged lines instead, if it bites.
- **Trim pass once feature complete:** refine the UI and vet waldo-join back down to size.

## Metrics from waldo-join clients to the relay (decided 2026-12-04)

- **Signed, not HMAC:** each POST signed with the identity's ssh key under its own namespace
  (`waldo-join-metrics`), checked against the segment's keys as package uploads are. No shared
  secret, since the relay isn't trusted with one.
- **What:** thermostat readings and steps (CPU/GPU C, watts, fan rpm or n/a, throttle), Mac model
  (`hw.model`), macOS version, pass and unit timings, error counts. Across machines, it answers
  where each Mac's fan comes on (waldo-join ADR 0005).
- **Nothing identifying:** no hostname, username, home paths or raw log lines (the log is full of
  `/Users/<name>` paths); an allowlist of fields, built for the purpose.
- **Kept in the relay's database, not the runs repo:** metrics aren't provenance.
- **The relay moves to Postgres** (a managed database is at hand), from SQLite's queue and segments.

## Upstream: #41-#48 landed; #49 is the one open PR (2026-12-01)

gmk merged #48 as it was on 2026-12-01 (main 4504189), bringing #41, #42, #46 and #47 with it; he
closed his own review findings on the branch (his finite-controls fix dd7007d replaced ours). Those
PRs are closed and their branches deleted on the Mac, in waldo-dev and on the fork.

- #49 join-utils is rebased onto main: two commits, a44a68c `bias_correction` and 581bf41 config
  checks on load and save (his review). Pushed, body updated. Waiting on his review; his runtime
  identity point landed with #48 as it was.

## Grow a model into join, then a long Python run (model-growth, parked 2026-11-28)

`waldo model grow` is built: compose `base.grow: {model, layers, seed}`, commit 09ba0c4 on branch
`model-growth` (Mac worktree `waldo-model-growth` and waldo-dev; not on the fork), off the old
model-merge 6da3f9e. Rebasing it onto main 4504189 conflicts in `internal/model/corpus_history.go`,
`internal/model/management.go` and `docs/adr/README.md`: a container job. ADR 0091. Grown origins live in
`<model.root>/.grows/<sha of GROWTH.json>` with LINEAGE.json holding the parent's history, so
join's history checks pass without grow-exp's bypass. Verified on v10 r0011: 8 -> 16 layers
identical logits (loss 0.937014), composed and trained 6 MLX steps, 508 lineage docs, no gaps.
Go tests pass; `testing/all.sh` not run yet.

Next, in order:
1. Rebase model-growth onto main (join is there now) so a plan's base can be a grown model;
   check join's planBase accepts it. Retire waldo-grow-exp (local only, never pushed).
2. Long Python plan: the 16-layer grown v10 on code/stack-v2-edu-python (waldo-index branch
   stack-v2-edu-python, 4eb07e3: 35 shards, 8.6G tokens; must be pushed for others to verify),
   `bias_correction: true` (#49, join-utils a44a68c), units by slice filter, run in chunks.
3. ADR 0090 optimizer-state carry (draft, untracked, Mac only: waldo-model-growth/docs/adr/):
   trainer and handover in join, now on main. Measured ~30% more gain per round (see waldito py-adam-* READMEs).

## Retire join's training closure for the lineage history (join-local)

join-local-b's ADR 0090 (2026-11-04) publishes `TRAINING-CLOSURE.json` and `provenance-<sha256>.json`
with each release so exports can attribute and disclose inherited training. Since #42 (2026-11-07)
the lineage walk does that from `LINEAGE.json` (`model.TrainingHistory`), and on the restack the EU
report and `ATTRIBUTION.md` moved to it: one owner. What's left of ADR 0090 is the closure files
themselves (`provenance.go`, merges unioning closures, pulls keeping them). Remove them and the
ADR, or rewrite it as "the lineage history serves disclosure", once the join PR is next.


## Keep the machine in a heat range while it trains (join-local worker, waldito launcher)

The throttle is fixed at launch: the launcher splits WALDO_GPU_THROTTLE once, `waldo model join`
passes it on, and the MLX worker reads it once at start (`GPU_THROTTLE` in mlx.py). Changing it
means a stop and relaunch, cheap now that hello-python-v9 saves every 150 steps. On the M2 Max,
0.25 kept the fans at 0 (about 50-60 C, chip 8-12 W) and 0.36 didn't (about 1,550 RPM at 67-74 C).
The setting a user actually wants is a range ("keep the fan off", "stay under 60 C"), not a number.

- Worker: re-read the throttle every ~30 s from a file named by WALDO_GPU_THROTTLE_FILE, falling
  back to the environment variable; the same in the inference worker. Needs a rebuilt ./waldo, so
  it lands between chunks.
- Launcher: write each identity's share to that file, and steer the shared budget from thermal.log
  toward the user's range (fan at 0, GPU temperature, or chip watts), with bounds and slow steps,
  since temperature lags power by minutes.
- Not part of the model-merge PR.

--- We should read through the logs from the training runs. Seems like as it gets closer to the 100% mark (set by WALDO_GPU_THROTTLE) that it should warmup slower. Because we're warming up then blowing past it. Might be environmental, because this room is also warm.... but at any rate I think it's worth tuning since it should be simple math. Halving the throttle on fan is correct, I just think we should be more mindful to avoid the fan-on state.



## Walk each unit's data once, in order (join-local)

Each pretraining round shuffles its unit's whole pool with a new seed, `pieceSeed(plan, round,
unit)` (internal/join/work.go), and trains its first 6.5 MB, so rounds are independent random
draws. Over hello-python-v8's 12 rounds about 20-46% of each unit's files are never seen (py-c's
pool is 105 MB, 78 MB is trained), while others repeat. Before asking anyone else to give their GPU
to a run, every hour should buy new data.

- Shuffle once per unit (seed by plan and unit, as the held-out set already is) and start round N
  where round N-1 stopped; WALDO already seeks into a prepared stream when resuming. A pass ends,
  then the next pass reshuffles.
- Balance units by filtered size (`waldito data mix` shows it) so `pretrain` rounds of
  `tokens_per_round` make about one pass each.
- Record the offset in each unit's compose so the run BOM shows exactly which records it trained.
- Needs a new plan; a running plan's composes can't change.

## Look inside the training data (waldito first, then upstream)

python-byte-v6 round 1, 2026-11-06: py-a's held-out loss didn't move (3.408 to 3.410) while its
training loss fell. Two throwaway Go programs built against `internal/shard` found why:

- Held-out records: a run's `PREFLIGHT.json` lists them as `<shard sha256>:<row>`; the shards sit
  in the lookaside cache (`waldo lookaside status`), and `shard.ReadRecordsAt` reads those rows.
  One file, ray's `map-of-ray.svg` (785K characters), was 57% of py-a's held-out bytes. A unit's
  held-out set is fixed for the whole run (seeded by plan and unit), so it would have held every
  round's probe; hello-python-v8's path filter drops it.
- Training mix: `shard.WalkRecords` over the six shards, by unit and file extension. Only ~41% of
  the bytes are `.py`; py-a is 29% `.svg`, 11% `.lock`, 10% `.json`; py-b 12% `.geojson`; records
  over 100 KB hold 27-61% of each unit's bytes. (Before the plan's content filters.)

Now `waldito data heldout <model or run>` and `waldito data mix <run.yaml>` (pyarrow over the cached
shards; mix applies the stage's content filters and matches waldo's included-record counts). After
those filters v6 is ~44% `.py`: py-a 34% (`.svg` 20%), py-b 29% (`.geojson` 28%, one 11.6 MB file
9%), py-c 64%. Upstream what proves useful. A plan can't filter by path or size today: record filters
cover licenses, languages, sources, exact metadata values, dates, and slices. A `source_path`
glob filter, or a record-size cap, would let a plan train on code; decide before restarting v6.

## Survive a network blip while closing (join-local)

python-byte-v5 round 4, 2026-11-06 02:42: Wi-Fi dropped while v5-2 and v5-3 were closing. Each
probe's `--evaluate-only` refreshes the managed index from GitHub, the fetch failed (DNS / i/o
timeout), and both identities exited. v5-1 had already closed and published, so it logged "nothing
until others finish" for 5 hours: the round needs 2 closers and the only one left had closed.
Relaunching resumes it.

- A failed index refresh could warn and use the checkout already on disk; a local run doesn't need
  GitHub to score held-out records.
- Done 2026-11-06 on join-local-b: `waldo model join` retries a failed step up to 6 times,
  doubling the wait, instead of exiting.
- Done 2026-11-12 in waldito: an identity that exits on a network error, once join's ~63 minutes
  of retries run out, restarts when GitHub answers (5 times a round at most). Launch with
  UV_OFFLINE=1 so uv never asks PyPI. The waldo fallback above stays undone, by choice.

## Say an unpublished plan is unpublished (waldito launcher)

Launching py-hello-waldo-v7 before publishing it passed check-plan (`name … not yet in the runs
repository` is a ✓) and then stopped with "runs/py-hello-waldo-v7 lists no identities …; set
JOIN_IDENTITY_PREFIX", which points at the wrong fix. When the plan isn't in the runs repository, say
so and print the publish steps (copy into the seed, pull, commit, push) instead.

## Check contamination before training (waldito check-plan, join-local)

py-hello-waldo-v8 trained 3 rounds (~6h) before its gate said "contamination policy failed": one
training record ("create a python script that counts from 1 to 4") was 0.83 like a gate record ("write
…"), over the 0 fuzzy matches allowed. Then it ran extra rounds, which retraining can't fix. check-plan
should run the gate's contamination check on the plan's corpora and name both records, and a gate
that fails only on contamination should stop the run instead of adding rounds.

## Restore the throttle when the launcher stops (waldito launcher)

Ctrl-C on py-hello-waldo-v8 left each identity's `gpu.throttle` at the thermostat's last value, 0.0104.
The measure.sh run after it caps generation at min(that, 0.10), so it scored at ~1% GPU, 10x slow. On
any exit, set it back to the budget (or remove it).

## Prune old models (local, decide first)

Each bot's model store holds ~800 models (58 GB per bot, 3 bots); the join store holds 19 GB. Every
merge reads the whole store to find ancestors, so size costs heat and time every round.

Bot 1's store by run: python-local-v3 140, python-bpe-v1 122, python-local-v5 115, code-m0 83,
python-local-v1 59, python-local-v2 55, python-byte-v1 51, bot-test-* 97, python-byte-v2 13.

Keep:
- anything a live plan pins as `base:` (python-byte-v2 pins python-byte-v1's round-3 merge)
- the final merge of each finished run whose README reports results, and code-m0's round 5
  (python-bpe-v1's base)
- the current round's start model of any live run (closers score it)

Candidates: bot-test-*, python-local-v1..v5, and every per-unit replica of a finished run.

To decide:
- Do deleted models need their small records kept (ADR 0084: the chain stays walkable only where
  node and origin records remain)? If so, prune needs a "drop weights, keep records" mode.
- Prune by run name, by age, or by "no live plan reaches it"?
- Join store (published copies) and bot stores together or separately?

## Throttle held-out scoring (join-local, done 2026-11-04)

Closers scored 9 models each per round at full GPU speed; WALDO_GPU_THROTTLE now applies to
`evaluate_model` too. Rebuild `./waldo` between launches.

## Cache weight hashes in the ancestor search (PR after #42)

`lineageIndex` inspects every model in the store per merge, and Inspect re-hashes each model's base
weights. Cost grows with the store; it's #42's listed limit, now felt every round. Cache verified
hashes by file size and mtime, or skip verification when only lineage is needed.

## Gradient clipping in the MLX worker (own PR)

python-byte-v1 at learning rate 0.0006 diverged in 3 of 13 units and never recovered (round 4 py-c:
1.6 to 5.1 at step 140). v2 at 0.0003 still spikes (py-a 2.3 to 4.8 at step 52; py-c flat at 4.15)
but recovers. The MLX worker has no clipping. Add a `max_grad_norm` stage parameter, recorded in the
run BOM, so a recipe states it.

## Closers merge units that got worse (join policy)

Replicas that diverge identically agree, so a unit whose probe loss ends above its start is merged.
Consider dropping a unit that made no progress even when its replicas agree.

## Resume the PR stack after #41 review

#41 answered (schema check, `model list` skips unreadable models). Then rebase #42 and join-local
onto it.

## Upstream crash window

- A crash between `initializeModel`'s rename and copying `base/model.safetensors` (or origin artifacts) leaves a model nothing can inspect; copy them in the `prepare` callback before the rename (found in lineage vet round 6).
- check-plan: refuse a plan whose longest model name won't fit. `waldo-<plan>-r0000-<unit>-<identity>`
  plus the closer's `-<12 hex>` must be at most 64 characters; python-hello-waldo-v1 was 65 and every unit was refused.
- check-plan: fail early on anything that fails late. Beyond name length: the gate's evaluation,
  records and evaluator files published beside run.yaml; the base pin's files and hashes on disk;
  every unit's sources readable. A launch should never train a round it can't close.
- launch: when `runs/<name>` isn't in the runs repository, say "not published yet" and print the
  copy and publish lines (all four files for a gated plan), not the JOIN_IDENTITY_PREFIX hint.
- launcher status: a long phase ("scoring py-b-mdagosta-v6-1-4c3726301368") pushes the throttle
  columns out of line; cut the phase to its column width.
- launcher summary: with one replica, each unit's loss after the round prints `None`
  (hello-python-ctl-v2); show the one replica's held-out loss.
