# Private Equity AI Partner Visibility Index (2026)

Open dataset of which firms **ChatGPT Search, Perplexity, Gemini, Google AI Mode and Microsoft Copilot** name when private equity teams search for help implementing AI in portfolio companies.

- **Live report:** [dourensystems.com/research/pe-ai-partners](https://dourensystems.com/research/pe-ai-partners)
- **License:** CC-BY-4.0
- **Current release:** v1.2, 21 Dec 2026: **90 answers** = 6 unbranded questions × 5 AI engines × 3 runs (19 Dec 17:00 UTC, 20 Dec 19:47 UTC, 20 Dec 23:58 UTC). 154 service firms named.

## Key findings (v1.2)

1. **A stable top, a noisy tail.** Global consultancies lead and appear on all three runs: KPMG and BCG (19 of 90 answers each), EY, Deloitte and PwC (16 each), McKinsey (12). DareData is the only specialist in the top 7 (13 answers, all 5 engines). Of the 154 firms, 64 were named only once.
2. **Specialists get most mentions but no single specialist dominates.** Specialist AI firms account for 58.1% of all firm mentions, global consultancies for 27.5%.
3. **Each engine has its own shortlist.** ChatGPT most often named NILG.AI, Perplexity CHOC, PromptPartner and Neurons Lab, Gemini EY, BCG and McKinsey, Copilot BCG and KPMG. Only BCG, KPMG, Deloitte, DareData and McKinsey were named by all five engines.
4. **Portuguese PE question:** the Big Four lead (KPMG in 13 of 15 answers), and Portuguese specialists appear repeatedly: DareData (7), Augusta Labs, BI4ALL (6 each), LTPlabs and NILG.AI (4 each).
5. **Directories are almost never cited as sources** (0.3% of cited domains). Engines cite firms' own service pages, articles and LinkedIn.

## Method

- **Questions (E01-E06):** five in English, one in Portuguese, written as a PE operating partner or business owner would search, without brand names. The exact prompts are in `dataset_card.md`.
- **Collection:** one answer per question, engine and run, from the engines' web interfaces in Lisbon. Full answer texts are used.
- **Extraction:** service firms named in each answer (consultancies, AI firms, integrators; not software tools, funds, media or directories) were extracted with a fixed rubric by an LLM and checked against the text. Every v1.0 firm name found in an answer text was extracted (319 of 319). A firm counts once per answer.
- **Per-answer firm lists** are in the JSON (`answers`), so the ranking can be recomputed. Answer texts are not redistributed.

## Limitations

- Engines change their answers between runs: for the same question and engine, a median of 25-50% of the named firms carried over from one run to the next. Treat ranks below the top 10 as indicative.
- Results describe these six phrasings, from logged-in sessions in one location, over two days.
- Google AI Mode and Gemini did not expose source URLs, so cited-domain statistics cover ChatGPT, Perplexity and Copilot.

## Publisher disclosure

Douren Systems publishes this dataset and implements AI systems itself. It appeared in 2 of the 90 answers (Perplexity, Portuguese question) and is excluded from every ranking.

## Quick verification

```bash
python3 scripts/score_pe_sov.py dataset/pe-ai-partners-2026-12-21-v1.2.json
```

## Version history

- **v1.2 (21 Dec 2026):** `dataset/pe-ai-partners-2026-12-21-v1.2.*`. The 13 first-run answers that v1.1 read as 4,000-character copies were re-read from the collector's full-text log: 4 more mentions (KPMG +2, BCG +1, McKinsey +1), no truncation left.
- **v1.1 (21 Dec 2026):** `dataset/pe-ai-partners-2026-12-21.*`. 90 answers instead of 30, confidence intervals, per-engine and Portuguese-question rankings, per-answer firm lists, limitations and publisher disclosure. Corrections to v1.0: its 30 data points were 30 answers (6 questions × 5 engines × 1 run), not 30 queries; 13 of those answers were truncated; and the v1.0 claim that almost no specialist boutiques appear for the Portuguese PE question did not hold.
- **v1.0 (19 Dec 2026):** `dataset/pe-ai-partners-2026-12-19.*`, kept unchanged for reference.
