# The World in One Image — 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Ryanefri10/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Ryanefri10/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Entry for [news-image-20261128](https://make.fun/bounty/news-image-20261128):
sum up Saturday 28 November 2026's world news in one image.

## The image

`entry.png` — 1024x1024, 601,946 bytes,
sha256 `1f8179dc720461974e1acee7d72a2b6e681d68f3d7d50355b3d2f4c4b5a8dd0a`

A newspaper front page: masthead dated **SATURDAY, 28 NOVEMBER 2026**,
a hero panel on the blast beside a school in Kunar, Afghanistan, a
2×2 grid of the day's other big stories, and a footer strip of
smaller items.

## Stories covered

1. **KUNAR, AFGHANISTAN — blast beside a school (hero).** An
   explosion at a mining-explosives depot beside a middle school in
   Asadabad kills seven students and injures nearly 100. (AP/Reuters,
   28 Nov.)
2. **UKRAINE — record drone night.** Russia says its air defences
   downed 1,246 Ukrainian drones overnight, a record claim; Kyiv
   offers a Black Sea ceasefire so food exports can flow.
   (Reuters/RFE/RL, 28 Nov.)
3. **RIYADH — missile over the capital.** Saudi air defences destroy
   a Houthi cruise missile aimed at Riyadh, the third weapon type
   fired at the kingdom in 72 hours. (28 Nov.)
4. **VICTORIA, AUSTRALIA — Labor loses after 12 years.** The
   Liberals win a landslide in the state election; Premier Ben Carroll
   concedes and Liberal leader Jess Wilson is set to become the
   state's first popularly elected female premier. (28 Nov.)
5. **TAIWAN — local elections under pressure.** Voters elect mayors
   and councils in 22 cities and counties and vote in a referendum on
   reversing the nuclear-free policy, as China sends 33 warplanes and
   eight warships around the island. (28 Nov.)
6. **ALSO TODAY —** Two MSF staff killed in an Israeli strike in Gaza
   City; Germany passes a record €556bn budget for 2027; Kenya cult
   leader Paul Mackenzie found guilty of 123 deaths; a Peruvian Air
   Force helicopter crash kills eight; Spain votes Sunday in a snap
   election; Uganda begins Africa's first trial of an mRNA vaccine
   against Ebola (Bundibugyo strain).

## How it runs

`main.py` is stdlib only (hashlib, os, struct, sys, zlib, pathlib). It
reads the vendored `entry.png`, walks every PNG chunk checking lengths
and CRCs through IEND, checks the IHDR (1024×1024, 8-bit, palette),
decompresses the IDAT payload to confirm a full frame, verifies the
1 MiB size cap and the sha256 digest, then copies the bytes to
`$MAKEFUN_OUTPUT_DIR/entry.png`. Run twice, the outputs are
byte-identical.

## License

MIT — see `LICENSE`.
