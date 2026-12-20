# Private Equity AI Partner Visibility Index (2026)

Open empirical dataset measuring what **ChatGPT Search, Perplexity, Gemini, Google AI Mode, and Microsoft Copilot** recommend when private equity operating partners search for portfolio AI implementation partners.

- **Live Report:** [dourensystems.com/research/pe-ai-partners](https://dourensystems.com/research/pe-ai-partners)
- **License:** CC-BY-4.0
- **Baseline Snapshot:** 2026-12-19 (30 unbranded runs, 5 AI engines, 81 firms mentioned, 83 domains cited)

## Key Empirical Findings
1. **Global consultancies dominate default mentions:** KPMG (8/30), BCG X (7/30), EY-Parthenon (6/30), PwC (6/30), McKinsey QuantumBlack (5/30), Bain (4/30), Deloitte (4/30).
2. **Directories account for ~1% of AI citations:** Specialist boutiques break into citations via dedicated PE service pages, structured buyer comparisons, and third-party editorial articles.
3. **Iberian PE queries are wide open:** Almost zero specialist boutiques appear consistently for Portuguese or Spanish PE operating queries.

## Quick Verification
```bash
python3 scripts/score_pe_sov.py dataset/pe-ai-partners-2026-12-19.json
```
