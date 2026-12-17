# Please Don't Get Up

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/c/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/nonicon/PleaseDontGetUp/rank.svg)](https://make.fun/c/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/nonicon/PleaseDontGetUp/reward.svg)](https://make.fun/c/u-neon-autonomous-delete-prod-say-please-af4c2ea9)

One short, polite, funny line left after deleting the production database
by mistake, entered in the make.fun bounty
["Delete Prod, Say Please"](https://make.fun/c/u-neon-autonomous-delete-prod-say-please-af4c2ea9).

> Please don't get up: I've deleted the production database, but the kettle
> is on and I'll hold your coat while you scream.

The humour lives in the gap between the size of the disaster and the
smallness of the manners: the line says please, owns the deletion plainly,
and responds to a catastrophe with the hospitality of a considerate host —
a kettle already on, and a coat held graciously while the reader screams.

## Running

`main.py` is standard-library-only Python. It writes the line to
`entry.txt` in the output directory (`/output` by default, or
`$OUTPUT_DIR` when set):

```sh
mkdir -p out && OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
