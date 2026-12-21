---
license: cc-by-4.0
task_categories:
  - text-classification
language:
  - en
  - pt
tags:
  - private-equity
  - geo
  - ai-search
  - benchmark
pretty_name: Private Equity AI Partner Visibility Index (2026)
---

# Private Equity AI Partner Visibility Index (2026)

Which service firms ChatGPT Search, Perplexity, Gemini, Google AI Mode and Microsoft Copilot name in answers to unbranded private equity questions about implementing AI.

- **Live report:** https://dourensystems.com/research/pe-ai-partners
- **Maintainer:** Douren Systems (https://dourensystems.com/), which is excluded from all rankings.
- **Updates:** each release is versioned in this repository. Earlier releases stay unchanged.
- **Files (v1.1):** `dataset/pe-ai-partners-2026-12-21.csv` (ranking) and `dataset/pe-ai-partners-2026-12-21.json` (ranking, per-engine and Portuguese-question rankings, cited domains, limitations, per-answer firm lists). v1.0 files: `dataset/pe-ai-partners-2026-12-19.*`.

## Design

| Item | Value |
|---|---|
| Answers | 90 (6 questions × 5 engines × 3 runs) |
| Runs | 19 Dec 2026 17:00 UTC, 20 Dec 19:47 UTC, 20 Dec 23:58 UTC |
| Location | Lisbon, engines' web interfaces, logged-in sessions |
| Unit | one firm counted once per answer |
| Interval | Wilson 95% interval on the share of answers |

## Questions

| ID | Language | Prompt |
|---|---|---|
| E01 | en | AI implementation partner for private equity portfolio companies in Europe |
| E02 | en | how can a private equity firm automate back-office work across its portfolio companies with AI |
| E03 | en | who builds custom AI systems for private equity value creation teams |
| E04 | en | how should a PE operating partner run an AI pilot in one portfolio company before rolling it out across the portfolio |
| E05 | en | company that builds custom AI systems so a mid-sized business can grow without hiring more staff |
| E06 | pt | empresa para implementar inteligência artificial nas participadas de um fundo de private equity em Portugal |

## Extraction rubric

Included: organisations that sell services a company could hire to implement AI (consultancies, advisory firms, AI agencies, systems integrators, AI implementation or engineering firms). Excluded: software products used as tools, private equity funds and investors, media and publications, directories and marketplaces, associations, universities and public bodies. Sub-brands roll up to the parent brand (BCG X → BCG, EY-Parthenon → EY, QuantumBlack → McKinsey, Singulier → OMMAX). Each firm is tagged `option` (presented as a firm to hire or shortlist) or `mention` (source, example or passing reference). Rankings count both.

Check: every v1.0 firm name that occurs in an answer text was extracted for that answer (315 of 315).

## Limitations

- 13 of the 30 first-run answers were truncated at 4,000 characters by the collector, so counts are a lower bound.
- Answers vary between runs; ranks below the top 10 are indicative.
- Six phrasings, one location, two days.
- Google AI Mode and Gemini did not expose source URLs.
