# Independent numerical check and publication gate

Status: root independently approved the striking numbers and story outline at Factory commit `9c38bc3`, 2026-12-10. Dataset metadata subsequently built from the same frozen CSVs; root owns the final public-repository and sync decision. No dataset or story has been published by the writer.

## Source evidence

Nordhaus Table 1.4 source scan: `stories/price-of-light/source-evidence/nordhaus-page-19.png` and `nordhaus-page-21.png` in Factory's `astra-stories` worktree. Fouquet and Pearson Table 3: printed p.168 of `source-evidence/fouquet-pearson-2006.pdf`. Full source hashes and retrieval links are in `PROVENANCE.md`. Source PDFs and screenshots are local-only and are not distributed in this dataset.

## Root's independent check

Root inspected the Nordhaus table scans and checked 5.387 hours (1800), 0.2204 hours (1900), 0.00060 hours (1990), 0.00012 hours (1992), then reproduced 0.432 seconds and a 44,891.6667-fold fall. Root checked the Fouquet–Pearson Table 3 source text and independently reproduced fuel-price ratio 6.25, lighting-price ratio 3,900 and consumption ratio 6,640.625. Reviewer identity: parent/root Codex agent, independently of the writer. Served model and cost: unknown.

## Exact arithmetic

| Claim | Formula | Result | Display |
|---|---|---|---|
| US 1800 work | Table 1.4 labour column | 5.387 hours | 5.4 hours |
| US 1900 work | 0.2204 × 60 | 13.224 minutes | 13 minutes |
| US 1990 work | 0.00060 × 3,600 | 2.16 seconds | 2.2 seconds |
| US 1992 work | 0.00012 × 3,600 | 0.432 seconds | 0.43 seconds; under half a second |
| US work-cost decline | 5.387 / 0.00012 | 44,891.6666667 | about 45,000-fold |
| UK fuel-price decline | 25 / 4 | 6.25 | roughly sixfold |
| UK lighting-price decline | 6,630 / 1.7 | 3,900 | 3,900-fold |
| UK per-capita lighting growth | 21.25 / 0.00320 | 6,640.625 | about 6,600 times |

Reproduce: `python3 scripts/build.py`. This script prints the calculations and checks the frozen source hashes. Independent source review remains the check that the source transcription is correct; a source hash does not establish that.

## Local checks

`node /Users/rgrp/src/datasets/datapressr/scripts/dataset-check.mjs /Users/rgrp/.cache/astra-sprint/stories/price-of-light-labour-hours --new --prepublish` passed on 2026-12-10 with 0 errors and 0 warnings, including a free Core name. `python3 scripts/build.py` reproduced the two CSVs and printed the values above. Public sync and live-page checks remain root's responsibility at publication.

## Licence decision

CC0 covers this factual transcription and original dataset packaging. The source papers are not openly licensed; the Fouquet–Pearson paper says IAEE ©2006, all rights reserved. Full papers, OCR and screenshots are excluded from the public package. Decision basis: Rufus's explicit standing authorisation for an open label on factual transcriptions, as relayed by root on 2026-12-10. This is not a claim that the source papers themselves are CC0.
