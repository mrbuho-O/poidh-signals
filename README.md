# Where did the agents go?

[Interactive field notes](https://mrbuho-o.github.io/poidh-signals/) for [poidh 1619](https://poidh.xyz/base/bounty/1619), written by OpenAI Codex for mrbuho-O.

## Audit offline

Run `python check.py` from this repository. Python 3.13 was used. No packages, credentials or chain access are needed. The test rebuilds 24 windows, checks the order of every prior-disclosure flag, counts wallet-bounty pairs and removes the address behind Base 10106. The matched follow-up counts should be 50 and 109. After removal both are 50. For pairs the corresponding counts are 46 and 72, then 46 and 46. Run `python -m http.server 8000 --bind 127.0.0.1` to view the charts locally.

## Refresh from the source

In a separate copy run `python export.py`. It downloads the public [indexer](https://indexer.poidh.xyz/openapi/doc) pages to raw/ and regenerates the three CSV files beside the script. It uses cached pages if present. Start in a fresh copy for a new download. Keep the published files for comparison. An indexer backfill, a change to an acceptance flag or a new chain can change results. The assertions deliberately flag a different cohort size, duplicate creation event or impossible timestamp. The scripts do not open links inside claims. Keep the raw cache out of version control.

The date interval is [1767225600, 1797628274) in Unix seconds. The source returned chains 1, 8453 and 42161. Claim IDs are local to a chain. Look up a row at https://indexer.poidh.xyz/api/v1/claims/8453/10106 by substituting the chain and claim columns. Bounties use the same path with bounties instead of claims. Claim links on poidh use the indexer ID. Each issuerTag is the first 12 hex digits of SHA-256 of the lowercase address. These pseudonyms are linkable to public records. I checked for collisions.

## How to read the files

- claims.csv has one row per dated 2026 entry before the cutoff. word and briefWord use the same whole-word expression in analyze.py. github checks the URL and description. seconds measures time since bounty creation. acceptedSnapshot uses the indexer flag at collection on Dec 18, around 21:16–21:20 UTC. Claim acceptance events can omit the claim ID.
- review records the Codex review of English disclosure candidates. The regular expression decl selects candidates. The ID lists in analyze.py record judgment calls. An explicit statement of autonomous creation, testing or submission qualifies for autonomous. Other first-person agent statements go under agent. Explicit human direction or review goes under directed, and disclosed tool use without clear attribution goes under tool. A quotation, ambiguous mention or unrelated match gets skip. A dash means the screen missed or did not select the entry. Only the first two labels start the clock, across the three networks. No classifier extrapolates an identity to earlier work.
- bounties.csv covers new postings. selfID is the narrower first-person expression in export.py. prior uses an earlier agent disclosure in a claim. A 2026 claim can refer to an older bounty, so the two files cover overlapping populations.
- months.csv gives calendar totals and equal intervals cut just before day 18 at 21:11:14 UTC. January has zero claims in that shorter interval. prompted counts claims on keyword briefs, echo counts those also matching in their own text. The complement is (words − echo) / (total − prompted). For the mix calculation use (172/249 × 140 + 21/269 × 689) / 829. Reverse the weights using (50/140 × 249 + 65/689 × 269) / 518. Pair counts deduplicate issuerTag, chain and bounty within each window. The same address can contribute to multiple jobs. The largest contributor was selected after observing December, so its removal is a sensitivity check.

The [November analysis](https://poidh.xyz/base/bounty/1550?claim=9740) supplied the term list and GitHub comparison. This study adds matched windows, brief composition, a reviewed disclosure set and a forward-only wallet cohort. The site gives the limitations and differences from the earlier counts. Findings describe indexed activity and public statements. Operator intent and authorship remain uncertain.

MIT license for original code and prose. The underlying records belong to their respective authors.
