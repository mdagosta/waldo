# py-hello-smoke

A few-minute smoke test of `waldo model join` on the upstream PR stack (model-join at 60f7c63). It
continues py-hello-waldo-v11's final merge with one round of one epoch on python-basics-v4-p10, three
identities, two replicas and two closers, and no gate. It checks that join still claims, trains,
verifies, merges and publishes with provenance; the model isn't meant to be better.

    UV_OFFLINE=1 SAVE_MINUTES=10 caffeinate -s ~/src/openwaldo/waldo-waldito/waldito py-hello-smoke
