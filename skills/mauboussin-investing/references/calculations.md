# Formula reference | units and timing

[Framework library](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Memo worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

These are project conventions for reproducible comparisons. The linked methods distinguish research arguments, practical extensions and illustrative calculations. Use one currency, perimeter and unit throughout each equation. For example, ₹ per share × shares in crore = ₹ crore. One percentage point equals 100 basis points. The calculation code takes 12% as 0.12.

## Run the offline calculations

Use Python 3.9 or later from this skill's root. Pass a single JSON object to `python scripts/analyze.py OPERATION` through standard input or as a single quoted argument. The tool reads local reference text or supplied numbers only. It never obtains company data or establishes the truth of assumptions. Keep a ledger separately. Rates are decimal fractions. Use amounts in matching units such as ₹ crore, shares in crore and price in ₹. Null, withheld and missing mean an unsupported result. For a single operator, run bridge, then reverse with its enterprise result, subtract the same adjustment from repriced EV and divide by closing shares.

### Contents

- Seven example calls and the input conventions below
- Operating returns and reinvestment
- Allocating funds and valuing claims
- Reproduce a price and distinguish tail regimes
- Evidence and reconciliation requirements

### Illustrative JSON inputs

- **returns** · `{"sales":1000,"profit":115,"opening":600,"closing":900,"earliest":500,"previousProfit":100,"rate":0.10,"uncertainty":1}`. Supply operating profit after tax. Omit rate if missing and skip economic profit. For lagged ROIIC use earliest = closing capital two years earlier.
- **bridge** · `{"price":200,"shares":5,"debt":250,"preferred":0,"minorities":30,"minorityBasis":"market","other":0,"cash":80,"stakes":0}`. Cash means excess cash only. Confirm all zeroes.
- **reverse** · `{"profit":100,"enterprise":800,"years":8,"rate":0.10,"incremental":0.04}`. Uses normalised year-one NOPAT. Rate is WACC. Incremental is a forward return assumption. The tailProfit20pctLower field is EV after a 20% cut in ending profit with explicit distributions unchanged. Scale is H+1 profit divided by starting profit.
- **lender** · `{"opening":100,"rate":0.13,"years":[{"profit":15,"dividend":5,"netIssue":0,"reportedClosing":110,"minimumBook":90}],"tailPVAtEnd":0}`. Rate is the equity charge. Zero tail for residuals is an assumption. Verify closing book and applicable capital floors. If either is missing, label projections illustrative. Unexplained changes require separate reconciliation.
- **groups** · `{"units":[{"kind":"operating","name":"Retail","owned":1,"enterprise":500,"netClaims":80},{"kind":"lender","name":"Loans","owned":0.6,"equity":200},{"kind":"insurer","name":"Life","owned":0.5}],"parentClaims":0,"parentCostPV":20,"elimination":0}`. List every material unit exactly once. Net claims exclude outside ownership. Parent claims net of non-operating assets and capitalised costs are positive deductions, elimination a signed adjustment. An insurer or missing material value blocks a total. Supply a group ledger and verify there are no duplicate interests.
- **bayes** · `{"prior":0.2,"hit":0.6,"falsePositive":0.2}`. Use documented conditional frequencies. Zero probability of the signal leaves the posterior undefined.
- **scenarios** · `{"states":[{"weight":0.55,"value":160},{"weight":0.45,"value":60}]}`. Use comparable present values and mutually exclusive exhaustive states.

Use the formula tables for manual work if Python is unavailable. Avoid substituting example inputs into a company analysis.

## Operating returns and reinvestment

| Measure | Calculation | Interpretation or stop rule |
|---|---|---|
| [F01](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/cash-flow.md) · Net operating profit after tax | Adjusted EBIT less operating taxes | Using EBIT × (1 − tax rate) is a proxy. Disclose financing and non-operating items. |
| [F01](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/cash-flow.md) · Free cash flow to the firm | NOPAT less net operating reinvestment | Net investment includes capex less depreciation, working capital investment and other operating commitments. Reconcile deals separately. |
| [F02](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/roic.md) · Invested capital | Operating assets less non-interest-bearing operating liabilities | Reconcile to financing capital net of non-operating assets. Do not use enterprise market value. |
| [F02](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/roic.md) · Historical ROIC | NOPAT / average IC | Check against (NOPAT / sales) × (sales / average IC). Suppress if average IC is near zero or negative. |
| [F02](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/roic.md) · Economic profit | NOPAT − WACC × capital | Average capital for the historical desk convention. Use opening capital in a forward roll-forward. |
| [F03](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/intangibles.md) · Capitalised spend | Opening asset + qualifying spend − amortisation | Use one tax convention for profit and capital. Verify unchanged cash flow. |
| [F04](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/reinvestment.md) · Lagged ROIIC | Change in NOPAT / preceding change in IC | Three capital dates for one year. A historical diagnostic, never a direct WACC test. Withhold if the denominator is within measurement uncertainty or nonpositive. |
| [F04](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/reinvestment.md) · Required reinvestment | Growth / prospective incremental return | Constant return, one-period lag. A share over 100% needs funding or different assumptions. |
| [F05](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/moat.md) · Entry hurdle | Annual avoidable costs / contribution per unit | Both at the same operating scale. Add the required capital charge for economic break-even. |
| [F06](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/demand.md) · Value per unit growth | (1 + value growth) / (1 + unit growth) − 1 | Same product scope. Zero ending volume makes the ratio undefined. |
| [F07](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/customers.md) · Customer NPV | Discounted survival-weighted cash contribution less acquisition cost | Include service costs and incremental investment. Avoid applying survival twice. |

## Allocating funds and valuing claims

| Measure | Calculation | Interpretation or stop rule |
|---|---|---|
| [F08](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/capital-allocation.md) · Deal value to buyer | PV of net benefits − premium − PV of integration costs | Use one control perimeter and a standalone baseline. |
| [F08](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/capital-allocation.md) · Annual savings hurdle | Upfront premium and costs × k / (1 − (1 + k)^−n) | n equal year-end payments at positive rate k. Multiply by (1 + k)^d for a delay of d years. |
| [F09](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/distributions.md) · Post-buyback value per share | (Equity value − cash used) / (shares − shares retired) | Cash purchase, no other changes. Remaining shares must be positive. |
| [F10](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/cost-of-capital.md) · Enterprise bridge | Ordinary equity + other operating claims − non-operating assets | Use compatible treatment of leases, preferred claims and minority interests. |
| [F10](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/cost-of-capital.md) · Two-source WACC | E / (D + E) × ke + D / (D + E) × kd × (1 − T) | Market weights and applicable debt tax benefit. Match cash-flow currency and inflation. |
| [F11](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/expectations.md) · General constant-growth value at H | NOPAT next year × (1 − g / r) / (WACC − g) | Constant perpetual reinvestment return r with WACC above g. Require positive r and feasible funding. |
| [F12](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/base-rates.md) · Posterior probability | prior × sensitivity / (prior × sensitivity + (1 − prior) × false-positive rate) | Undefined if the signal has zero probability. No unverified priors. |
| [F13](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/scenarios.md) · Expected present value | Sum of state weight × present value | Mutually exclusive exhaustive states. Weights sum to one. |
| [F13](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/scenarios.md) · Break-even favourable probability | (Price − low value) / (high value − low value) | Unequal outcomes. Outside 0–1 means no feasible two-state explanation. |
| [F14](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/markets.md) · Exit time | Units / (stressed daily volume × participation rate) | Check market impact and available trading windows. |
| [F15](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/decisions.md) · Brier loss | (Forecast probability − observed zero or one)^2 | Score comparable events against a prespecified baseline. |
| [F16](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/incentives.md) · Incremental receivables proxy | Annual credit sales × extra days / 365 | Holds the daily revenue rate constant. Test seasonality. |
| [F17](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/lenders.md) · Historical ROE | Attributable profit / average matching equity | Report the exact book convention and exceptional items. |
| [F17](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/lenders.md) · Equity value | Opening book + PV of future residual income | Use opening equity for the annual charge. Include a tail and reconcile clean surplus. |
| [F18](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/segments.md) · Segment effect | Sum over segments of prior weight × change in margin | Mix effect uses current margin × change in weight. Show rounding and eliminations. |

## Reproduce a price rather than asserting one

Let N be normalised profit for year 1, g the explicit annual profit growth rate, r the return on incremental investment, k the WACC and H the number of years of investment. The historical desk examples use end-year timing.

1. Start year 1 with N. In each year distribute profit × (1 − g / r). Invest the balance and earn the first incremental profit next year.
2. Discount each distribution using its year number. At H add the present value of N × (1 + g)^H / k. Growth subsequently stops, while ending earnings persist. This is a particular continuing regime. It differs from a rapid erosion of existing margins.
3. Evaluate both endpoints, g = 0 and g = r. For positive r above k, the multiple increases with g. Below k the ordering reverses. A higher reinvestment share can destroy value. At r = k every feasible growth path in this model gives N / k. Price either fails to fit or leaves growth indeterminate.
4. If target EV is outside the two endpoint values, report the interval and no solution. Otherwise bisect within [0, r] only when a unique solution exists. For other cash-flow shapes test monotonicity and possible multiple roots. Compare prices to each bound at its own scale. The reverse function treats relative endpoint differences up to 10⁻¹² as rounding. It withholds growth if the endpoint values differ by at most 10⁻¹⁰ in relative terms, or if the best candidate fails to reproduce the target within 10⁻¹⁰ (precision-limit).
5. Deduct the net claims adjustment from the reconstructed EV and divide by ending shares. Report the resulting price error, terminal share, implied business scale and at least one alternative path. A valuation identity does not establish commercial feasibility.

**Which tail is implemented?** The general table allows ongoing growth. The calculator sets subsequent growth to zero and retains the ending level of profit. In [R178, p. 34](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_theneglectedvaluedriver_ltr.pdf#page=34), a gradual reduction in the excess return on future investment can leave more value than an immediate end to value creation. Erosion of existing earnings is a separate assumption.

**Tail check.** At perpetual r = k the general continuing value collapses to next year’s NOPAT / k for any feasible g below k. For a separate stress, reduce sustainable ending profit by 20% with the earlier cash flows held fixed. EV then falls by 20% of the base tail share. Treat this as a sensitivity. A forecast needs an explicit path for margin erosion.

**Lender check.** Under clean surplus, start with opening common book. Add attributable earnings and net equity issued, subtract dividends. Annual residual = earnings − required equity return × opening book. Discount residuals, then add opening book and the discounted value of subsequent residuals. In the reference function, netIssue means new ordinary capital less buybacks. Enter dividends separately. The input tailPVAtEnd is the value of residuals after the forecast measured at the final forecast date, excluding closing book. A zero tail assumes no further excess returns. A second calculation discounts dividends less net issues, plus closing book and that tail at the horizon. Adjust material dirty-surplus items and changing owner claims before interpreting per-share value.

**Independent support** · [Terminal growth and reinvestment](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/termvalue.pdf#page=13) · [Financial firm valuation](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/finfirm09.pdf) by Aswath Damodaran. See [F11](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/expectations.md) and [F17](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/lenders.md) for the project’s choices.

**Implementation** · [Reference functions](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/engine.mjs) for route selection, returns, claim bridge, reverse DCF, Bayes, scenario aggregation and lender residual income. Every claim adjustment is explicit, including a documented zero. The returns function uses a project screening threshold of one millionth of the largest of sales and absolute opening and closing capital, or the supplied absolute uncertainty if greater. For the lagged change it uses the two preceding capital levels and uncertainty. Pass a realistic uncertainty in capital units. The numerical screen alone cannot establish economic materiality. A null result means the measure was withheld or undefined. The model never fills a missing input with a reported zero.

## Evidence and reconciliation requirements

- **Routes in the linked research desk.** An operating company needs verified positive year-one NOPAT (profitTest = positive) before a price solve. For a mixed group, unitTest = operating or lender means every material unit and claim has been reconciled. The lender choice includes F17. Unchecked units or a material specialist business block the total. The user supplies these assessments.
- **Outside claims.** With nonzero minorities, supply minorityBasis as market or book-proxy. Only a labelled book proxy can be negative. Present an independent ownership valuation alongside that sensitivity.
- **Common equity.** For each period, supply reportedClosing when checking published book and minimumBook for a known common-equity floor in monetary units. A mismatch or breach stops the schedule. Without those inputs, the result is arithmetic only. Reconcile other comprehensive income separately. Never convert a regulatory percentage into a book threshold without matching its capital and exposure definitions.
