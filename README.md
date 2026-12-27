# The Mauboussin Project

An independent guide to analyzing businesses with research by Michael J. Mauboussin and collaborators. No affiliation with the authors or their employers. Original reports remain with their publishers.

**M4 · Analytical framework library · Council review completed 27 December 2026**

[Choose an analytical framework](frameworks/index.md) · [Use the decision memo](frameworks/worksheet.md) · [Start with the five Indian cases](examples/india-guide.md) · [Explore the research map](knowledge/atlas.md) · [Browse all 184 records](knowledge/research.csv) · [Use the analysis workflow](pilot/analysis.md) · [Audit the evidence](docs/coverage.md) · [Review decisions](docs/review.md)

Every Research entry in the [archive snapshot](https://www.michaelmauboussin.com/#writing) has a reading, an application and a challenge. Ten are extended studies, 169 are concise notes based on accessible report text, and five draw on the Council’s page-level evidence pending local verification. Links distinguish authors’ research from our tests. The [18 methods](frameworks/index.md) connect every reading to business decisions. They include [formulas and timing conventions](frameworks/formulas.md), a decision tree, worked numbers, failure conditions and 36 checks. The independent bank and segment methods are project extensions. Installation, platform packaging and the public application follow separately.

## Apply the framework

- **Operating business** · Start with the [cash flow bridge](frameworks/cash-flow.md), separate [existing returns](frameworks/roic.md) from [new returns](frameworks/reinvestment.md) and [test what the price requires](frameworks/expectations.md).
- **Lender or mixed group** · Use [opening equity and credit constraints](frameworks/lenders.md) or [value the segments](frameworks/segments.md) before comparing with group equity.
- **Incomplete evidence** · Estimate [customer payback](frameworks/customers.md) or a [demand hurdle](frameworks/demand.md). Record which missing fact would permit a stronger conclusion.
- **Reproducible methods** · [Reference implementation](frameworks/engine.mjs) and [regression checks](tests/frameworks.mjs). Monetary inputs must use consistent units and rates use decimals.

## Research by theme

- [Base rates and forecasting](knowledge/field-guide/base-rates-and-forecasting.md) · 20 notes
- [Capital allocation](knowledge/field-guide/capital-allocation.md) · 19 notes
- [Cash flow and accounting](knowledge/field-guide/cash-flow-and-accounting.md) · 13 notes
- [Competitive strategy](knowledge/field-guide/competitive-strategy.md) · 21 notes
- [Decisions and behaviour](knowledge/field-guide/decisions-and-behaviour.md) · 25 notes
- [Investment process](knowledge/field-guide/investment-process.md) · 13 notes
- [Market structure](knowledge/field-guide/market-structure.md) · 25 notes
- [Returns and growth](knowledge/field-guide/returns-and-growth.md) · 7 notes
- [Risk and probability](knowledge/field-guide/risk-and-probability.md) · 10 notes
- [Skill and luck](knowledge/field-guide/skill-and-luck.md) · 6 notes
- [Valuation and expectations](knowledge/field-guide/valuation-and-expectations.md) · 15 notes

## Reading guide

### Ten foundation studies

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

Use Python 3 and Node.js 18 or newer, with no third-party packages. From the repository root run `python tests/catalogue.py`, `node tests/frameworks.mjs`, `python tests/valuation.py`, `node examples/dmart.mjs`, `node examples/india.mjs` and `node examples/costco.mjs`. The checks cover the catalogue, note links, assumptions and model arithmetic. See [the review protocol](docs/review.md) for judgments that require primary-source evidence.

The index credits Kevin Gee and Mayur Jain as described on the author’s site. Paper-specific attribution appears in the notes. No source PDFs are redistributed. For education only.
