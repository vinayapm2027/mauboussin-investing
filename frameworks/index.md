# Company analysis framework library

Start with a decision. A route identifies the next analysis to attempt. The planner cannot verify filings, accounting treatments or the quality of a forecast. Select incomplete accounts whenever a material claim or reconciliation is missing. Pick the relevant route, identify the information that could reverse your view and record it in the [analysis worksheet](worksheet.md). Each method has a principle, required data, calculation, decision rule, worked example, failure warning and two checks.

This is an independent application of research by Michael J. Mauboussin and collaborators. The routes, checklists, examples and model conventions are our synthesis. The titles below lead to methods. Research IDs in a method lead to individual readings with original-source links.

## 1 · Choose the business

| Business | Start here | Continue when evidence permits |
|---|---|---|
| Operating company | [F01](cash-flow.md) → [F02](roic.md) → [F03](intangibles.md) | Check new investment in [F04](reinvestment.md) and its defences in [F05](moat.md). |
| Customer or subscription business | [F07](customers.md) → [F06](demand.md) | Reconcile customer value to company cash before using operating returns. |
| Bank or other lender | [F17](lenders.md) | Use matched equity claims, capital limits and credit losses. Ignore industrial EV ratios. |
| Mixed group | [F18](segments.md) | Run the relevant route for each unit. Consolidate parent claims and costs once. |
| Insurer | [F16](incentives.md) → [F13](scenarios.md) | Stop before valuation. Seek underwriting, reserve development, investment and solvency evidence. |

## 2 · Choose what the evidence allows

- **Only operating metrics.** If unit contribution and acquisition cost are known, estimate a unit threshold through [F06](demand.md) or [F07](customers.md). Request costs and the missing accounts. For a lender begin with a funding reconciliation in [F17](lenders.md).
- **Incomplete accounts.** Build a partial bridge. Keep unsupported line items blank. Decline a return ratio if its numerator, denominator or time basis is missing.
- **Matched accounts, no price.** Compare returns with opportunity cost in [F10](cost-of-capital.md) or [F17](lenders.md). Find a break-even margin, required utilisation or maximum capital charge. Skip any assertion about what investors have priced in.
- **Matched accounts and a dated price.** Confirm positive normalised profit for year one. For a profitable operating company, reconcile claims in [F10](cost-of-capital.md) then apply [F11](expectations.md). If no feasible solution exists, show the bounds. For a lender use the separate equity route. For a group, list every business and claim. Confirm coverage only after reconciling ownership and values. A material insurer or unresolved unit blocks a group total.

## 3 · Choose the decision

- **Growth and competition.** Use [F06](demand.md) for physical demand, [F05](moat.md) for competitive mechanism and [F04](reinvestment.md) for the return on the next investment.
- **Deployment of surplus cash.** Compare internal projects and deals in [F08](capital-allocation.md), then examine distribution transfers in [F09](distributions.md) and management incentives in [F16](incentives.md). A lender needs a capital adequacy check first.
- **A different view from the market.** Combine [F11](expectations.md) or [F17](lenders.md) with [F12](base-rates.md), [F13](scenarios.md) and [F14](markets.md). State the strongest opposing case. Without a credible path to a different outcome, keep the conclusion open.
- **Before filing the memo.** Use [F15](decisions.md) to record the operating test, its review date and the original evidence. A completed checklist measures work performed. It is never a confidence score or investment signal.

## Methods and worked questions

| Method | Decision question |
|---|---|
| [F01 · Perimeter and cash flow](cash-flow.md) | How much cash can the operations distribute after funding the business? |
| [F02 · Returns on existing capital](roic.md) | What produced the return on the capital already in place? |
| [F03 · Intangibles and employee awards](intangibles.md) | Does accounting hide investment or compensation? |
| [F04 · Returns on new investment](reinvestment.md) | What will the next rupee of investment earn? |
| [F05 · Sources of competitive advantage](moat.md) | Why might customers stay and rivals fail to copy the business? |
| [F06 · Demand, pricing and capacity](demand.md) | How much demand and capacity must the forecast absorb? |
| [F07 · Customer economics](customers.md) | Will the next customer cohort repay its acquisition cost? |
| [F08 · Investment and acquisitions](capital-allocation.md) | Should capital go into a project, a takeover or back to owners? |
| [F09 · Distributions and dilution](distributions.md) | Did continuing shareholders gain from the payout? |
| [F10 · Claims and cost of capital](cost-of-capital.md) | What cash flows and capital providers belong together? |
| [F11 · Price-implied expectations](expectations.md) | What would have to be true for this price to work? |
| [F12 · Base rates and updating](base-rates.md) | How unusual is the forecast, and what evidence should move it? |
| [F13 · Scenarios, flexibility and loss](scenarios.md) | Which outcomes matter most, and when can management change course? |
| [F14 · Market structure and edge](markets.md) | Why might a different interpretation be worth acting on? |
| [F15 · Decision quality](decisions.md) | Would this decision earn the same grade after a different outcome? |
| [F16 · Management and incentives](incentives.md) | Does the organisation reward behaviour that compounds value? |
| [F17 · Banks and other lenders](lenders.md) | Does the lender earn enough for the equity its risks require? |
| [F18 · Segments and lifecycle](segments.md) | Where does a group create value, and what belongs to the parent? |

## Worked route · two questions about DMart

**First, what did the last investment earn?** Using the [DMart case and sources](../examples/dmart.md), the ₹352.29 crore increase in operating profit after tax divided by ₹3,060.23 crore of prior net investment gives 11.51%. Removing three deposit categories increases estimated prior investment to ₹4,058.59 crore, lowering the ratio to 8.68%. This is the [incremental return test](reinvestment.md). The counterintuitive change comes from movements in deposit balances across years.

**Second, what did the reference price require?** The [reverse calculation](expectations.md) gives 24.04% annual NOPAT growth at 25% prospective incremental returns and 11% WACC over twenty investment years. That requires reinvesting roughly 96.16% of profit. Extending the investment period to 25 years lowers the required growth to 20.68%. These are retrospective conditions at the 30 March 2026 benchmark. The FY26 results arrived later.

**Working conclusion.** The assumptions require much better incremental economics than the simple historical ratio demonstrates. A store rollout could depress early returns while sites mature. To distinguish that explanation from cannibalisation, compare sales density and contribution at opening cohorts through years two to four against matched mature catchments. Include transferred sales from nearby stores. If mature cohorts still fall short of the assumed return after adjusting the capital base, shorten the high-return period or lower the return. Neither change supports the same price without another assumption moving.

## How to use the library

All 184 research records have one primary location in the reading lists. Other links show supporting ideas. Five entries are explicitly marked as Council evidence. Use those five as leads only until verified against the original. The bank and group workflows are extensions with supporting references.

- [Formula reference](formulas.md) · units, timing, solvability and mathematical checks.
- [Analysis worksheet](worksheet.md) · reusable decision memo and checklist.
- [India guide](../examples/india-guide.md) · five local examples and a US comparison.
- [Core research sequence](../knowledge/synthesis.md) · ten foundation studies.
- [Source audit](../docs/coverage.md) · evidence levels and outstanding checks.
- [Review decisions](../docs/review.md) · model disputes and validation.
