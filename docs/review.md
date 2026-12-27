# Milestone review protocol

**M1 and M2 · 27 December 2026 · Three Model Council reviews completed.** Perplexity Max ran the catalogue, methods and India questions in separate sessions, each with GPT-6.3 Astra, Claude Opus 5.5 and Gemini 4 Neon. Inputs were public links and review questions. The first two used the [original M1–M2 revision](https://github.com/vinayapm2027/mauboussin-investing/tree/e1779726c85429fb149fbc4141f3a6f890398d7d). The third tested the DMart numbers and assumptions against public filings before publication. Private session links and raw responses stay outside this repository.

## Decisions after the reviews

### 1 · Catalogue and editions

All three matched 184 entries and agreed on the priority dates and Paul Johnson credit. The Council used archive data files, complementing our original live filter check. Astra reported matches for all 47 rows with weaker source access. Opus relied on some wrappers. Gemini could open fewer originals and preferred leaving more rows provisional. See the [coverage record](coverage.md) for row-level fields, two month-only dates, R036 and R109 contributor updates and the R156 printing warning. An externally reported match does not qualify an entry as studied. Full credit roles and all alternate copies still need checking.

### 2 · Framework and Costco

The models reproduced the FY26 proxy, the 35.85× ten-year limit and the 17.52% growth requirement under the case assumptions. They differed on year one. We retain a flat first year and label the 15 subsequent increases. Assuming an immediate increase requires a separate explanation of prior investment. Astra flagged a fixed default multiple in the script. It now follows the cash policy, with tests for both extremes. The original interactive calculator had already repriced cash.

Opus and Gemini highlighted the 16% Costco example in [R170, exhibit 34](https://www.morganstanley.com/im/publication/insights/articles/article_measuringthemoat.pdf#page=53). We verified the calendar year and intangible adjustment and separated it from our proxy. The [revised case](../examples/costco.md) also tests leases, tariff refunds, awards, discount rate and the continuing value. Warehouse sales by opening year are available. Profit and cannibalisation by cohort remain unresolved.

Two proposed changes failed direct checks. In [R178, exhibit 25](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_theneglectedvaluedriver_ltr.pdf#page=41), Gemini used a 0.35 correlation as a fade rate. Retailing shows 0.19 fade and consumer staples distribution and retail 0.10. Neither is a Costco estimate. The Council synthesis also suggested page 47 for the [R175 formula](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_capitalallocation.pdf#page=46). A visual check confirms page 46. We retained it and clarified the input date for R131. Model access to some original reports varied. The 1997 and 2026 Microsoft examples use different terminal assumptions.

### 3 · India and DMart

All three reproduced the supplied baseline financial calculations. Astra cautioned against reading causation from aggregate data. Opus emphasised new-store maturation. Gemini attributed more of the annual density decline to the timing of openings. The [DMart case](../examples/dmart.md) uses the disclosed year-end area denominator, checks a matching quarter and proposes tests by store vintage and PIN code. It keeps the cause open.

All three flagged bank deposits. Removing the three deposit lines reduces lagged ROIIC from 11.51% to 8.68%. We retain both definitions and an intermediate test. At full reinvestment for 20 years, the exact maximum is (1.25 ÷ 1.11) raised to 20, divided by 0.11, or 97.80×. This rejects one model's 98.18×. We checked the price with two historical services. An exchange daily file and store-level cash returns remain outstanding.

## 4 · M3 knowledge base and India applications

On 27 December 2026 one additional Perplexity Max Model Council session used GPT-6.3 Astra, Claude Opus 5.5 and Gemini Neon. It checked five difficult early PDFs, four recent interpretations and the four new India calculations against public material. This was a targeted challenge using the [M2 catalogue](https://github.com/vinayapm2027/mauboussin-investing/tree/78b6a8f9f72b86cbd50879485b1f60c8765ee787) and issuer disclosures. It covered nine papers, with no exhaustive independent review of the 174 finished notes. The four individual and combined review artefacts remain in the private session.

**Accepted evidence.** All three models reported opening the five [priority originals](coverage.md) and agreed on dates, credits and counts. We carry these as Council evidence, separately labelled in every view. The models confirmed the four supplied company calculations. Some reviewers needed alternate copies for Asian Paints and HDFC Bank. Astra received public copies from the coordinator, so the retrieval paths were partly shared. Our calculations use the company or exchange documents linked in the cases.

**Disagreements and decisions**

- [R155](../knowledge/field-guide/cash-flow-and-accounting.md#r155) and [R160](../knowledge/field-guide/returns-and-growth.md#r160) · Astra considered underinvestment a possible explanation for very high ROIC. Opus and Neon highlighted the opposite mechanism. Heavy historical investment may be missing from recorded capital. The workflow now separates that accounting question from evidence of inadequate current spending.
- [R153](../knowledge/field-guide/competitive-strategy.md#r153) and [R167](../knowledge/field-guide/valuation-and-expectations.md#r167) · A share outcome cannot identify low costs by itself. The distinction between pre-financing and post-financing metrics is in the multiples research. The broader reconciliation of leases, minority interests and cash is a project application. The bank route is also our extension.
- [R025](../knowledge/field-guide/valuation-and-expectations.md#r025) · Opus questioned the historical reconciliation. Astra distinguished forward sensitivities from retrospective attribution. We leave the proprietary split unreplicated.
- [Asian Paints](../examples/asian-paints.md) · The published value and volume changes support a realisation proxy. Mix and discounts cannot be separated from aggregate totals.
- [Titan](../examples/titan.md) · Explanations differed on the scale of the acquisition impact. Our geographic bridge isolates mix and margins and reconciles rounding. Damas EBIT remains unknown.
- [HDFC Bank](../examples/hdfc-bank.md) · Different equity definitions produced different returns. We show two reproducible proxies. The bank’s detailed averaging convention remains unresolved. A sale gain and floating provision warrant joint scrutiny.
- [Maruti Suzuki](../examples/maruti-suzuki.md) · The share of unit growth is observable. Export profit is missing. Our contribution crossover is a scenario, with no implied management forecast.

### Retest and use

Run `python tests/catalogue.py`, `node examples/dmart.mjs`, `node examples/india.mjs` and `node examples/costco.mjs`. Discounting economic profits is an algebraic cross-check on implementation. It cannot validate business assumptions. Use Council at milestones and for material disputes. Use calculations and direct evidence checks on every change.

## M4 · Framework review · 27 December 2026

One Perplexity Max Model Council session reviewed [the published M4 version](https://github.com/vinayapm2027/mauboussin-investing/tree/e91b7a3467b30b0a60142d78fa3e90c5a73d7dc1/frameworks). GPT-6.3 Astra, Claude Opus 5.5 and Gemini Neon each reported inspecting the engine, formulas, index, test file, catalogue and seven priority methods. They consulted R154, R155, R160, R175, R178 and R179. Astra used raw files when the directory page failed. Opus used alternate report copies where necessary. Reviewers traced code and independently calculated examples. The project ran the tests locally. The Council did not re-audit the company filings or every historical interpretation.

### Findings and decisions

| Issue | Decision and verification |
|---|---|
| False solution · high | All three identified a tolerance tied to the largest attainable value. We reproduced the old result. With profit 100, a 10% hurdle, 60% incremental return and 80 years, the old solver accepted a target of 500 and returned about 1,000. It now tests each boundary locally, verifies the final price and withholds a result when precision is insufficient. |
| Unstable returns | Opus and Gemini flagged tiny denominators. [F02](../frameworks/roic.md) withholds a 12,000% result when capital moves from −100 to 102. The relative floor is a project convention. Analysts still supply uncertainty. |
| Evidence and ownership | Astra flagged loss-making operators. Opus and Gemini challenged mixed groups. The planner now asks for verified profit or unit coverage. An insurer, missing claims or unverified group coverage blocks a group total. In [F18](../frameworks/segments.md) both ownership approaches give 520. The lender stake enters once. |
| Minority interests | All three requested clearer assumptions. We retained a signed balance only as an explicit book proxy with a warning. A negative market estimate is rejected. [F10](../frameworks/cost-of-capital.md) shows the effect of replacing book with an economic estimate. |
| Lenders | Opus identified direct support for the equity approach in R154. [F17](../frameworks/lenders.md) separately labels our residual-income extension. With opening equity 100, earnings of 15 in each year, dividends of 5 and 4, a 13% charge and no further excess returns, both methods give 102.3181. Tests include net issues, a terminal residual, a supplied capital floor and a closing-book mismatch. |
| ROIIC | The reviewers agreed on the lag. Gemini identified the missing warning in R154. [F04](../frameworks/reinvestment.md) distinguishes the lagged 15% from the contemporaneous 5%. Neither is a project hurdle test. |
| Continuing value | Astra accepted the flat-profit convention. Opus wanted broader sensitivities. Gemini preferred fade. We kept the stated model after checking R178, p. 34. [F11](../frameworks/expectations.md) and [the formula reference](../frameworks/formulas.md) separate returns on future investment from erosion of existing profit. |
| Intangibles and funding | We added [F03](../frameworks/intangibles.md) to partial operating accounts and verified that the worked adjustment leaves free cash flow unchanged. No useful life, external financing or Indian tax rule is assumed automatically. F04 shows the funding gap. |

### What the checks establish

For profit 100, eight years and a 10% hurdle, a 10% incremental return leaves growth indeterminate at 1,000 and makes 1,050 infeasible. With a 4% incremental return, a target of 800 implies 2.329% growth and 58.23% reinvestment. A permanent fall to 80 profit also fits 800 with no growth. A match does not prove the cause.

- [Framework tests](../tests/frameworks.mjs) enumerate 120 base selections with qualifying evidence where required, then test the additional evidence restrictions separately. The 36 checks are prompts on 18 pages. Each of 184 readings has one primary assignment. Five still rely on Council evidence. These counts measure structure and coverage.
- The 96 economic-profit paths compare opening capital plus discounted residuals and tail with cash flow. They share the same economic assumptions. The new [independent valuation tests](https://github.com/vinayapm2027/mauboussin-investing/blob/main/tests/valuation.py) use an 80-digit growing-annuity calculation over 1–100 years. Of 1,890 cases, 1,260 reproduce a unique solution, 540 are infeasible and 90 are indeterminate.
- Run `node tests/frameworks.mjs` and `python tests/valuation.py` in addition to the catalogue and six case checks. A selected route cannot certify that an analyst has reconciled the underlying filings.

## Choose the review method

| Point | Check every time | Reserve for independent model review |
|---|---|---|
| M1 · Inventory | Counts, valid dates, unique identifiers, URL structure, note linkage | All discrepancies, competing editions and a sample across venues |
| M2 · Pilot | Formulas, unit tests, quoted figures and page references | All ten note interpretations, 1997/2026 comparison and the worked case |
| M3–M4 · Synthesis | Every row and calculation | Each new framework, contested readings and a stratified batch sample |
| M5–M7 · Distribution | Test suite and links | Blind company tests, scope limits and release claims |
| M8–M10 · Portal | Accessibility, citations, cost and abuse limits | Public explanations, model behavior and high-impact changes |

## Review brief

Give three models the same versioned public evidence and question. Request independent answers before revealing the other responses. Rotate the emphasis across rounds so that a single model is never the sole checker of a claim.

1. **Source review.** Find misattribution, missing caveats, date mismatches or claims unsupported by the cited page. Flag when an exhibit or paper could not be accessed.
2. **Quantitative review.** Recompute from the filings, with attention to time alignment, enterprise claims, dimensional consistency and terminal economics. Produce a counterexample where possible.
3. **Investment challenge.** Identify the best competing explanation, weak reference classes and evidence that would reverse the conclusion. Distinguish business quality from expectations.

Ask a separate synthesizer to preserve disagreement, minority findings and uncertainty. Resolve each factual dispute against a dated primary source or a reproducible calculation. If evidence remains insufficient, publish the uncertainty or hold that claim. A vote cannot override a source.

### Copyable question

> Using only the supplied public material, assess the specified milestone against the acceptance criteria. Independently identify the most consequential error you can substantiate. For each finding return the artifact and line or page, claim, exact evidence location, reproduction or counterexample, severity, recommended correction, and confidence. Distinguish missing access from a refutation. State the strongest reason your own objection might fail. Do not infer missing values. If no material issue is found, state which checks you actually completed.

### Reusable review packets

- M1 — [Catalogue](../knowledge/research.csv), [coverage log](coverage.md), R002, R004, R005, R156, R175 and every row with a comment. Check whether the date and edition evidence justify each classification.
- M2 — [Notes](../knowledge/notes/), [comparison](../knowledge/synthesis.md), [case](../examples/costco.md), [calculator](../examples/costco.mjs) and the two cited SEC filings. Recalculate the FY2026 denominator and the maximum ten-year multiple. Challenge the cash policy, lag, implied growth, and the mismatch between a quarterly average price and year-end balance sheet.

- India — [DMart](../examples/dmart.md), [calculator](../examples/dmart.mjs) and the linked NSE filings. Reconcile deposit movements, lease treatment and time-weighted area. Determine what could refute each interpretation.

Record version, models, evidence accessible to each, individual findings, dissent, adjudication and retest. Hold release of a disputed material calculation until resolved. Exclude credentials, private company data, unpublished source code and full third-party PDFs from external review packets. Use public links and our own analysis.

[Perplexity’s description of Model Council](https://www.perplexity.ai/help-center/en/articles/13641704-what-is-model-council)

## Public release review

**27 December 2026 · v1.0.0.** One Perplexity Model Council session brought together GPT-6.3 Astra, Claude Opus 5.5 and Gemini 4 Neon. We supplied a release description and a [public baseline](https://github.com/vinayapm2027/mauboussin-investing/tree/a0b807354bbf32ffa9b08a9a7422c535b7197319). The Council reported reading the raw README, coverage and DMart material. Its GitHub tree reader was blocked. It did not see the private packages, run code or install a skill. The final release checks are independent of that review.

| Issue raised | Decision and verification |
| --- | --- |
| Reuse terms missing at baseline | State the file-level split. Include full MIT terms, the CC BY 4.0 declaration, legal-code link, attribution and third-party exclusions in each native package and the full kit. Verify the copies against source. |
| Platform packaging | Test name, root layout, supported extensions, file counts and sizes against the [Claude](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills), [Perplexity](https://www.perplexity.ai/help-center/en/articles/13914413-how-to-use-computer-skills) and [Gemini](https://support.google.com/gemini/answer/18977944?hl=en) documentation. Keep the ChatGPT format tied to the previous exercise. Its [help page](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) does not guarantee a universal ZIP format. |
| DMart hindsight | The existing case disclosed the date mismatch in its valuation section. Put the warning before the decision and in the native and portable rules. Add an optional case cutoff to the selector and a separate human exercise. [Avenue Supermarts disclosed the FY26 results on 2 May](https://api.dmartindia.com/corporate/content/file/v1/3/agOkw8H5wxhsBWvm0gbYA7C51777722428/ASL%20-%20Financial%20Results%20for%20Q4%20%26%20Year%20FY%2026.pdf#page=1). The historical closing quote relies on the cited secondary sources. |
| Evidence strength | Retain provisional dates and the five indirect warnings. The archive total was challenged because one feed supplied 181 records. The Council subsequently identified three additional records. Our independent check remains the 184 unique entries from the original filtered snapshot, not a guarantee of a future site count. |
| Third-party copies | Reviewers differed on whether linking to reprints should block the release. Remove a book download link and retain a bibliographic pointer. Prefer publisher copies. Do not package research PDFs or grant rights over them. |
| Indian examples | Use dated, historical comparisons. For public teaching examples the project chooses prices older than 30 days and excludes price targets and trade recommendations. See the [SEBI circular](https://www.sebi.gov.in/sebi_data/attachdocs/may-2026/1778242522289.pdf). This project makes no determination about the legal status of a particular user or activity. |
| Independent installation | Keep the guide, packaged test results and provider account tests distinct. Verify the archive payloads before publication and check public access and actual download bytes after publication. |

The reviewers agreed that missing licences, untested package constraints, historical leakage and uninspected final assets warranted a hold. The [release checks](release.md) address those concerns. An end-to-end test of one earlier ChatGPT installation does not establish compatibility across all products, plans or accounts.
