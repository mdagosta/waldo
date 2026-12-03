# relay-live-v1

The first live round through the [waldo-join](https://github.com/mdagosta/waldo-join) relay:
py-hello-smoke's few-minute round (one epoch on python-basics-v4-p10 from py-hello-waldo-v11's final
merge, three identities, two replicas, two closers), published to
[mdagosta/waldo-join-runs](https://github.com/mdagosta/waldo-join-runs). Join is unchanged: its pushes
go to the relay through `git-remote-relay`, and the relay commits them in batches as the `waldo-join`
App. The three identities run at once, so they race for claims. It checks the relay, not the model.

Publish the plan over SSH yourself (the relay refuses run files), start the relay as the App, then:

    RUNS_REPO=https://github.com/mdagosta/waldo-join-runs JOIN_EMAIL=relay-live@waldo.invalid ROUNDS=1 \
      GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=url.relay::http://127.0.0.1:8787/.pushInsteadOf \
      GIT_CONFIG_VALUE_0=https://github.com/mdagosta/waldo-join-runs PATH=~/src/openwaldo/waldo-join:$PATH \
      UV_OFFLINE=1 SAVE_MINUTES=10 caffeinate -s ~/src/openwaldo/waldo-waldito/waldito relay-live-v1

## Results
