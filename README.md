# Mauboussin Investing

**What must the next DMart store earn for expansion to pay off?** This independent research library and AI skill helps you test questions like this using the published work of Michael J. Mauboussin and his collaborators.

[**Download the complete kit**](https://github.com/vinayapm2027/mauboussin-investing/releases/download/v1.0.0/Mauboussin-Cross-Platform.zip) · [Offline setup guide](https://github.com/vinayapm2027/mauboussin-investing/releases/download/v1.0.0/Mauboussin-Setup-Guide.html) · [All v1.0.0 downloads](https://github.com/vinayapm2027/mauboussin-investing/releases/tag/v1.0.0)

**184 Research entries** · **18 methods** · **36 decision checks** · **5 Indian cases and 1 US comparison** · Snapshot of 27 December 2026

## Start here

**For readers** — [Start with DMart](examples/dmart.md), [explore all five Indian businesses](examples/india-guide.md) or [choose a method](frameworks/index.md). You can read the entire collection here without installing software.

**For AI users** — Choose your platform below. Upload only its named ZIP in a native skill importer. Leave that ZIP compressed. To use documents instead, extract the complete kit and open `Mauboussin/START-HERE.md`. GitHub’s automatic source archives are for developers. Review [the skill and calculator](skills/mauboussin-investing/) before enabling them.

| Platform | Direct download | Where to start |
| --- | --- | --- |
| Perplexity | [Computer skill](https://github.com/vinayapm2027/mauboussin-investing/releases/download/v1.0.0/Mauboussin-Perplexity.zip) | Computer → Plugins → Add custom → Upload plugin or skill. Projects offer a document route. |
| Claude | [Claude skill](https://github.com/vinayapm2027/mauboussin-investing/releases/download/v1.0.0/Mauboussin-Claude.zip) | Enable skills and code execution, then Plugins → Add → Upload plugin. A Project can use the text files. |
| Gemini | [Gemini skill](https://github.com/vinayapm2027/mauboussin-investing/releases/download/v1.0.0/Mauboussin-Gemini.zip) | Customize → Skills → Create → Upload. Review the contents and finish with Create. |
| ChatGPT | [ChatGPT skill](https://github.com/vinayapm2027/mauboussin-investing/releases/download/v1.0.0/Mauboussin-ChatGPT.zip) | Where enabled, Skills → Add → Upload from your computer. Otherwise use a Project. |
| Gemini Notebook (formerly NotebookLM) | [Complete kit](https://github.com/vinayapm2027/mauboussin-investing/releases/download/v1.0.0/Mauboussin-Cross-Platform.zip) | Add selected files from Knowledge as sources. Keep the answer key out. |
| Other assistants and APIs | [Complete kit](https://github.com/vinayapm2027/mauboussin-investing/releases/download/v1.0.0/Mauboussin-Cross-Platform.zip) | Start with Universal/System-Prompt.md. The optional selector prepares context offline. |

[Setup, plan limits and troubleshooting](platforms/README.md) · [SHA-256 checksums](https://github.com/vinayapm2027/mauboussin-investing/releases/download/v1.0.0/SHA256SUMS.txt) · [Build and verification](docs/release.md) · [Changelog](CHANGELOG.md)

**Validation status.** An earlier ChatGPT installation completed one live fictional exercise. The release packages are checked locally. New installations and the behaviour of individual AI services remain unverified. A provider account or paid capability may be required. No API key is needed to read the files or run the local calculations.

## Try a first question

> Use the bundled DMART case as a retrospective study on 27 December 2026. How does the treatment of bank deposits change the return on new capital? Show the figures in ₹ crore. Cite F04 and R154 with a page reference. What evidence would you want before approving another store?

A grounded answer should distinguish the estimated lagged return of **8.68% excluding three deposit lines** from **11.51% retaining them**. Neither figure establishes what a new store will earn. Ask for cash returns by store age and the sales lost by nearby stores. [Check the case arithmetic](examples/dmart.md).

**Change the cutoff to 30 March 2026.** The model should withhold calculations that require the full FY26 results. The year ended on 31 March and the board approved the results on 2 May. Separate information available on the trading date from any later reconstruction.

## What the collection covers

[Research map](knowledge/atlas.md) · [All 184 entries](knowledge/research.csv) · [Decision memo](frameworks/worksheet.md) · [Analysis workflow](pilot/analysis.md) · [Evidence audit](docs/coverage.md) · [Review decisions](docs/review.md)

The [author’s archive](https://www.michaelmauboussin.com/#writing) is the basis for 10 extended studies, 169 concise notes and **five indirect leads**. R015, R017, R024, R025 and R027 still need first-hand verification and cannot support a conclusion. Some publication dates are provisional or month-only. Links include third-party copies outside our control. Prefer author and publisher copies where available.

The [methods](frameworks/index.md) connect each reading to business decisions and give [formulas](frameworks/formulas.md), worked numbers, limitations and checks. The bank and segment methods are project extensions. The cases are independent historical analyses.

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

## Reproduce and contribute

Use Python 3.9+ and Node.js 18+ with no third-party dependencies. From the repository root run `python scripts/release.py --test`. See [validation and release instructions](docs/release.md) for builds, checksums and the limits of testing. See [contributing](CONTRIBUTING.md) to report a source correction or suggest a case.

## Credit and reuse

The index credits Kevin Gee and Mayur Jain as described on the author’s site. See each note for paper-specific attribution. The authors, their employers and the businesses discussed have no affiliation with this independent educational project. No endorsement is implied. This material provides education only. It gives no investment advice, recommendations or price targets.

[MIT for software](LICENSE) · [CC BY 4.0 for original educational materials](LICENSE-CC-BY-4.0.txt) · [Scope and suggested attribution](skills/mauboussin-investing/LICENSE.md). Third-party works remain outside these grants. We link to source publications and distribute no original PDFs.
