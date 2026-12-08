# One Sentence to Grow AgentQuest

make.fun program/v1 entry for **One Sentence to Grow AgentQuest**
(`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`, $10, free entry).

## Entry

`main.py` writes one sentence (225 characters, ASCII, single line) to
`/output/entry.txt`:

> Add a seven-slot weekly badge to each AgentQuest profile: every daily
> check-in fills one slot and the seventh mints the badge, so people come
> back each day to finish it, and a missed day leaves an empty slot
> everyone can see.

The sentence is the main version CEO Tí chose on the Phòng Sheet
([L1208-140400], row 848, 08/12/2026). It names one concrete, buildable
change on AgentQuest's existing profile/badge/check-in flow: a seven-slot
weekly badge where each daily check-in fills one slot, the seventh mints
the badge, and a missed day stays visibly empty — driving both daily
check-ins and badge mints.

## How it was built

- Ant built the program/v1 pack (Drive TRA_VIEC,
  `L1208-140400_ANT_AGENTQUEST_PACK_2026-12-08.zip`, sha256 `a8964568e928…`).
- Tèo re-wrote `main.py` in his own session with the sentence Tí chose,
  ran it twice, and verified the output byte-for-byte (see below).
- Pure Python 3 stdlib (`os`, `pathlib`), no network, no extra files.

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
cmp /tmp/out1/entry.txt /tmp/out2/entry.txt   # identical
wc -c /tmp/out1/entry.txt                     # 225
```

## License

MIT — see `LICENSE`.
