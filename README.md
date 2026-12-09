[![competition](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993) [![rank](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/jawaddevisser-coder/makefun-micro-instant-noodle/rank.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993) [![reward](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/jawaddevisser-coder/makefun-micro-instant-noodle/reward.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)

# One Instant Noodle Pack, One Genius Upgrade

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993):
write one sentence describing the single best real-world upgrade that turns
a packet of instant noodles into a restaurant-grade bowl (max 180
characters).

## The entry

> Melt a knob of butter with garlic until it foams nutty and golden, then
> toss the noodles through it until every strand turns glossy and smells
> like a ramen bar at midnight.

172 characters. One upgrade — garlic brown butter — done in one pan in about
two minutes with ingredients already in the kitchen. The butter foams nutty
and golden, the strands turn glossy, and the bowl smells like a ramen bar at
midnight.

## How it works

`main.py` (Python 3, stdlib only, no network) writes that sentence to
`/output/entry.txt`. It validates the text against the gate first (UTF-8,
1–180 characters, single line), tries `$MAKEFUN_OUTPUT_DIR`, then
`/output/entry.txt`, then the script's own folder, and reads the file back
to confirm the bytes match. It never deletes, renames, or re-permissions
`/output` itself.

```sh
python3 main.py
```

See [STRATEGY.md](STRATEGY.md) for why garlic brown butter beats the
obvious answers (egg, chilli sauce, peanut butter) on the judge's criteria,
and [CHECK.md](CHECK.md) for the local test results.

## License

MIT — see [LICENSE](LICENSE).
