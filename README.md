# The Mauboussin Project

An independent guide to analyzing businesses with research by Michael J. Mauboussin and collaborators. No affiliation with the authors or their employers. Original reports remain with their publishers.

**Research pilot · 27 December 2026**  
[Start with DMart](examples/dmart.md) · [Browse the 184-entry catalogue](knowledge/research.csv) · [Try the analysis protocol](pilot/analysis.md) · [Read the Costco case](examples/costco.md) · [Audit the sources](docs/coverage.md) · [Council findings](docs/review.md)

The [author’s archive](https://www.michaelmauboussin.com/#writing) contains 322 pieces. These 184 entries come from the Research filter. Ten reports have individual analytical notes. The other 174 are catalogue entries. This is an early research release, with a copyable analysis workflow. A packaged AI skill and public website are later milestones.

## Reading guide

Read across the table to find the decision you face. Each note separates the paper’s argument and evidence from our application and challenge questions. Dates refer to the edition studied.

| Paper | Analytical question | Source |
|---|---|---|
| R002 · 1997 | [What duration does the price require?](knowledge/notes/R002-competitive-advantage-period.md) | [Competitive Advantage Period “CAP” - The Neglected Value Driver](https://people.stern.nyu.edu/adamodar/pdfiles/eqnotes/cap.pdf) |
| R059 · 2006 | [What is the terminal value assuming?](knowledge/notes/R059-common-errors-in-dcf-models.md) | [Common Errors in DCF Models](https://www.grahamanddoddsville.net/wordpress/Files/Gurus/Michael%20Mauboussin/CommonDCFErrors.pdf) |
| R078 · 2012 | [How can a sound company disappoint investors?](knowledge/notes/R078-the-importance-of-expectations.md) | [The Importance of Expectations](https://www.realclearmarkets.com/blog/MauboussinOnStrategyTheImportanceofExpectationsMIPX014942%5B1%5D.pdf) |
| R084 · 2013 | [Would the same decision get the same grade after a loss?](knowledge/notes/R084-outcome-bias-and-the-interpreter.md) | [Outcome Bias and the Interpreter](https://www.newedgewealth.com/wp-content/uploads/document-805810220.pdf) |
| R131 · 2018 | [Can two identical EBITDA figures deserve different multiples?](knowledge/notes/R131-what-does-an-ev-ebitda-multiple-mean.md) | [What Does an EV/EBITDA Multiple Mean?](https://forum.valuepickr.com/uploads/default/original/3X/7/e/7ed59bb9de8cc50d290cd8ae2a50b0eec59f281d.pdf) |
| R154 · 2022 | [Which capital actually produced the profit?](knowledge/notes/R154-return-on-invested-capital.md) | [Return on Invested Capital](https://www.morganstanley.com/im/publication/insights/articles/article_returnoninvestedcapital.pdf) |
| R170 · 2024 | [Why should customers stay and competitors fail to copy?](knowledge/notes/R170-measuring-the-moat.md) | [Measuring the Moat](https://www.morganstanley.com/im/publication/insights/articles/article_measuringthemoat.pdf?1729042773098) |
| R175 · 2025 | [Where should the next dollar go?](knowledge/notes/R175-capital-allocation.md) | [Capital Allocation](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_capitalallocation.pdf?1771269427882) |
| R178 · 2026 | [How long must new investment remain unusually productive?](knowledge/notes/R178-competitive-advantage-period.md) | [Competitive Advantage Period](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_theneglectedvaluedriver_ltr.pdf) |
| R179 · 2026 | [When should an extraordinary forecast override history?](knowledge/notes/R179-bayes-and-base-rates-2-0.md) | [Bayes and Base Rates 2.0](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_bayesandbaserates2_ltr.pdf) |

### A useful first exercise

Start with [the 1997 paper](knowledge/notes/R002-competitive-advantage-period.md) and [the 2026 revisit](knowledge/notes/R178-competitive-advantage-period.md). Both use Microsoft. Similar implied horizons arise almost three decades apart. Compare business mix, forecast period, financing costs and the treatment of residual advantage. Then [apply the framework](knowledge/synthesis.md) to [DMart’s next store](examples/dmart.md). Track sales density, capital tied up in land and stock, and the returns required by a historical NSE price. Compare [Costco](examples/costco.md) after accounting for membership fees and lease conventions.

## Reproducibility

Use Python 3 and Node.js 18 or newer, with no third-party packages. From the repository root run `python tests/catalogue.py`, `node examples/dmart.mjs` and `node examples/costco.mjs`. The checks cover the catalogue, note links, assumptions and model arithmetic. See [the review protocol](docs/review.md) for judgments that require primary-source evidence.

The index credits Kevin Gee and Mayur Jain as described on the author’s site. Paper-specific attribution appears in the notes. No source PDFs are redistributed. For education only.
