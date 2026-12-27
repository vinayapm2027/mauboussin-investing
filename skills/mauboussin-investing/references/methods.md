# Methods and decision checks

Independent analytical procedures. Look up each R-ID in readings.md. Use the checklists only after collecting evidence.

### Contents

- F01 · Perimeter and cash flow
- F02 · Returns on existing capital
- F03 · Intangibles and employee awards
- F04 · Returns on new investment
- F05 · Sources of competitive advantage
- F06 · Demand, pricing and capacity
- F07 · Customer economics
- F08 · Investment and acquisitions
- F09 · Distributions and dilution
- F10 · Claims and cost of capital
- F11 · Price-implied expectations
- F12 · Base rates and updating
- F13 · Scenarios, flexibility and loss
- F14 · Market structure and edge
- F15 · Decision quality
- F16 · Management and incentives
- F17 · Banks and other lenders
- F18 · Segments and lifecycle

## F01 · Perimeter and cash flow

> How much cash can the operations distribute after funding the business?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

A cash flow statement groups transactions for reporting. Valuation needs a consistent boundary around operating activity. Start from the same subsidiaries, periods and claims on both sides of the calculation. [R146](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/cash-flow-and-accounting.md#r146) and [R183](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/cash-flow-and-accounting.md#r183) motivate the reconciliation.

##### Evidence to gather

Two sets of consolidated accounts, the tax reconciliation, working capital, cash and debt notes, investment purchases, asset disposals and the share award schedule. Identify acquisitions and foreign exchange movements.

##### Calculation

Use adjusted operating profit less operating cash tax for NOPAT. If using a normal tax rate as a proxy, show adjusted EBIT × (1 − rate). Unlevered free cash flow = NOPAT + noncash operating charges already deducted − cash operating investment − increase in noncash operating working capital. Subtract other net operating investment once. Preserve economic compensation costs.

##### Decision rule

If growth consumes all available cash, split upkeep from expansion and test the return on expansion in [F04](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/reinvestment.md). If reported cash generation depends on advance payments, slow sales and reverse any temporary release. For a lender take [F17](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/lenders.md) before using these equations.

##### Worked example

An illustrative Indian distributor earns ₹160 crore of EBIT at a 25% operating tax rate. With ₹30 crore depreciation, ₹70 crore capex and ₹15 crore tied up in working capital, free cash is ₹65 crore. If ₹10 crore of the apparent inflow came from delaying suppliers, normalised free cash drops to ₹55 crore.

**Watch for** · Do not equate the change in book capital with cash investment without removing write-offs, currency translation and other noncash changes. A fair-value gain can boost earnings without supplying operating cash.

##### Checks before relying on the result

- [ ] Reconcile taxes, noncash charges, capex, acquisitions and working capital to the same scope.
- [ ] Explain each difference from reported operating cash flow, including interest and supplier finance.

**Start with** · [R146](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/cash-flow-and-accounting.md#r146) · [R183](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/cash-flow-and-accounting.md#r183) · [R154](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R154-return-on-invested-capital.md)

**Reading IDs** · R005, R011, R014, R021, R146, R162, R171, R183

## F02 · Returns on existing capital

> What produced the return on the capital already in place?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

A high percentage can come from margins, turnover or a depleted capital base. The rupees earned after the capital charge show the scale of value creation. Use [R154](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R154-return-on-invested-capital.md) for measurement and [R160](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/returns-and-growth.md#r160) for how returns change.

##### Evidence to gather

Operating profit after tax, revenue, beginning and ending operating assets and non-interest-bearing operating liabilities. Obtain equity, financing claims, excess cash and non-operating investments independently.

##### Calculation

Operating invested capital = operating assets − non-interest-bearing operating liabilities. Cross-check against book equity including minority interests + interest-bearing debt and comparable financing claims − non-operating assets. Average IC = (opening IC + closing IC) / 2. ROIC = NOPAT / average IC = operating after-tax margin × capital turnover. Historical economic profit = NOPAT − WACC × average IC.

##### Decision rule

When capital changes sharply during a period, use time weights or show the endpoint approximation. When the denominator is tiny or negative, suppress the ranking and examine absolute profit, unit cash flows and the source of financing. The reference function withholds ROIC, turnover and economic profit if either endpoint is nonpositive or average capital falls below its measurement threshold. Capital moving from −₹100 crore to ₹102 crore averages just ₹1 crore. Dividing ₹120 crore by that average produces a misleading 12,000%. Rebuild the time path and check supplier funding before comparing businesses.

##### Worked example

An illustrative ₹1,000 crore of sales, ₹120 crore of NOPAT and capital moving from ₹700 to ₹900 crore produce a 12% margin and 1.25× turnover. ROIC is 15%. A 10% hurdle leaves ₹40 crore. Estimate the next opening separately.

**Watch for** · Taking goodwill out of the denominator may help compare operations. Keep a second view including purchase premiums when judging management. Maintain the lease convention in profit, capital and the valuation bridge.

##### Checks before relying on the result

- [ ] Reconcile operating and financing capital with a line for every adjustment.
- [ ] Show the margin × turnover check and one alternative cash or acquisition policy.

**Start with** · [R154](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R154-return-on-invested-capital.md) · [R160](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/returns-and-growth.md#r160) · [R174](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/capital-allocation.md#r174)

**Reading IDs** · R001, R008, R091, R112, R154, R160, R174

## F03 · Intangibles and employee awards

> Does accounting hide investment or compensation?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

Expensing expenditure with durable benefits can depress both recorded capital and profit. Recasting can raise or lower returns. [R155](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/cash-flow-and-accounting.md#r155) shows why an unusually high return may reflect missing assets. A lower adjusted return alone cannot establish underinvestment. Compare maintenance needs, product renewal, customer losses and investment opportunities with the costs of restoring them.

##### Evidence to gather

At least one useful life of expenditure by vintage, evidence of continuing benefit, tax treatment, grant and vesting information, unvested claims and a reconciliation to reported spending.

##### Calculation

Under the project’s simplified after-tax convention, capitalise only qualifying spend net of its same-year tax benefit. Closing asset = opening asset + qualifying after-tax spend − after-tax amortisation. Add the net increase to both NOPAT and net investment, then average the adjusted capital. State whether amortisation starts this year or next. Model future awards as a cost or dilution and treat outstanding claims consistently.

##### Decision rule

If customer or product evidence indicates rapid decay, shorten the life and repeat. Without adequate vintages use a range and keep the reported calculation. If an asset already sits on the balance sheet, reverse any duplication first.

##### Worked example

Start with after-tax qualifying spend of ₹30 crore and amortisation of ₹18 crore. A ₹60 crore opening asset closes at ₹72 crore. Add ₹12 crore to both profit and investment and ₹66 crore to average capital. Free cash flow is unchanged. With ₹120 crore original NOPAT and ₹300 crore average capital, ROIC falls from 40% to 36.07%.

**Watch for** · The simple tax convention assumes immediate deductibility. If book and tax schedules differ, track deferred taxes explicitly. A change that creates free cash purely from reclassification signals an error.

##### Checks before relying on the result

- [ ] Record the qualifying share, useful life, amortisation start and a sensitivity.
- [ ] Reconcile unchanged cash flow and show exactly where employee awards enter value.

**Start with** · [R149](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/cash-flow-and-accounting.md#r149) · [R155](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/cash-flow-and-accounting.md#r155) · [R159](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/cash-flow-and-accounting.md#r159)

**Reading IDs** · R018, R019, R139, R149, R152, R155, R159

## F04 · Returns on new investment

> What will the next rupee of investment earn?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

Current profitability combines assets of many ages. [R175](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R175-capital-allocation.md) relates the change in profit to earlier investment. [R154, pp. 22–23](https://www.morganstanley.com/im/publication/insights/articles/article_returnoninvestedcapital.pdf#page=22) cautions against using historical ROIIC as a project return. Do not compare that ratio directly with WACC. Forecast the new project’s cash flows, timing and risks separately.

##### Evidence to gather

Three capital dates, two NOPAT periods, investment vintages, openings, closures, initial losses, price changes and a comparable period for existing assets.

##### Calculation

One-year lagged ROIIC = (NOPAT this year − NOPAT last year) / (IC last year − IC two years ago). For a k-year window ending at t, divide NOPAT(t) − NOPAT(t−k) by IC(t−1) − IC(t−k−1). In a stable one-period lag model, growth = reinvestment share × prospective return on new capital.

##### Decision rule

If the change in capital is small relative to plausible measurement error, negative, or driven by a deal, withhold a point inference. Compare matched cohorts and a longer window. If growth exceeds the prospective return, a fully internally funded model cannot deliver it.

##### Worked example

Profit grows from ₹100 to ₹115 crore. Capital goes ₹500 → ₹600 → ₹900 crore. Lagged ROIIC is 15%, while the contemporaneous calculation gives 5%. If ₹9 crore of the profit gain arose on existing assets, the remaining ₹6 crore is only a starting point for attribution. A 12% growth plan at 20% returns requires reinvesting 60% of NOPAT. At an 8% prospective return, the same growth requires 150%. Every ₹100 crore of profit then needs ₹50 crore of other funding before distributions. Model issuance, borrowing costs and ownership changes before relying on that path.

**Watch for** · A margin recovery on existing capacity can create a spectacular incremental ratio with no repeatable new opportunity. For the growth model, estimate the next investment’s prospective return independently of the historical ratio.

##### Checks before relying on the result

- [ ] Show the three capital dates and why this lag fits the investment.
- [ ] Separate incumbent gains from new project earnings and reconcile cash needed for growth.

**Start with** · [R175](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R175-capital-allocation.md) · [R154](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R154-return-on-invested-capital.md) · [R137](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/valuation-and-expectations.md#r137)

**Reading IDs** · R031, R037, R042, R066, R068, R082, R085, R114, R137, R141, R147, R184

## F05 · Sources of competitive advantage

> Why might customers stay and rivals fail to copy the business?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

A durable advantage needs a mechanism that creates value and lets the company retain a share of it. [R170](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R170-measuring-the-moat.md) distinguishes size of the economic spread from its duration. [R153](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/competitive-strategy.md#r153) treats observed share as an outcome to explain.

##### Evidence to gather

Comparable net prices, customer switching evidence, delivered costs, volumes, share trends, supplier terms and the minimum efficient size of a rival. Define the relevant customer problem and substitutes first.

##### Calculation

Compare willingness to pay less supplier opportunity cost across alternatives when those bounds can be estimated. Track realised price less unit cost separately. Compare capital needed for the same throughput. Estimate the break-even scale for an entrant as avoidable fixed cost / positive contribution per unit.

##### Decision rule

If scale lowers current cost, compare plants at similar utilisation. If cumulative learning matters, compare defects by cumulative output. If a network is decisive, ask how one extra participant helps existing users. If all gains reach buyers, look for retention or turnover before extending the advantage period.

##### Worked example

A rival facing ₹30 crore annual avoidable cost and ₹150 contribution per unit needs 20 lakh units to break even before a capital charge. An accessible local market of 12 lakh units appears insufficient. A multi-product rival sharing half the fixed cost would need only 10 lakh units.

**Watch for** · A price premium can reflect a temporary shortage. Lower costs can follow an unsustainable cut in service. Identify the rival response that would erode the observed return first.

##### Checks before relying on the result

- [ ] Identify who captures the benefit and how the benefit reaches margin, turnover or retention.
- [ ] Specify the competing technology, entry cost, leading indicator and condition for shorter duration.

**Start with** · [R170](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R170-measuring-the-moat.md) · [R153](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/competitive-strategy.md#r153) · [R165](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/competitive-strategy.md#r165)

**Reading IDs** · R002, R015, R022, R026, R039, R048, R054, R071, R081, R120, R153, R165, R170

## F06 · Demand, pricing and capacity

> How much demand and capacity must the forecast absorb?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

A market ceiling, adoption path and achievable share answer distinct questions. Replacement demand becomes important as penetration matures. Price, product mix and physical volume affect profitability differently.

##### Evidence to gather

Eligible buyers, penetration, unit frequency, replacement intervals, net price, mix, backlog, installed capacity, yield and the next step in fixed costs. Use the same period and channel throughout.

##### Calculation

Annual units = new adopters × first purchase + eligible installed cohorts × replacement rates, summed across cohorts. Sales = units × realised value per unit. Change in value per unit = (1 + sales growth) / (1 + volume growth) − 1. Compare contribution after variable costs per bottleneck hour when lines compete.

##### Decision rule

If required share exceeds the addressable market, reopen adoption assumptions. If forecast output exceeds effective capacity, add lead time, capex and ramp losses. When the firm ships through dealers, check final sales and inventory before treating shipments as demand.

##### Worked example

Asian Paints reported 12.4% volume and 10.2% value growth in domestic decorative paint for Q4 FY26. The ratio of indices gives −1.96% average realisation. A product mix change can produce the same number as additional rebates. Track identical packs by channel to distinguish them.

**Watch for** · A higher order backlog can signal supply constraints or cancellable orders. Do not apply a group margin to the domestic volume series. A larger export share of incremental units need not imply a larger share of profit.

##### Checks before relying on the result

- [ ] Match units, price and channel boundaries. Separate first purchases from replacements.
- [ ] Translate the forecast to required share, effective capacity and investment dates.

**Start with** · [R104](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/competitive-strategy.md#r104) · [R032](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/competitive-strategy.md#r032) · [R114](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/returns-and-growth.md#r114)

**Reading IDs** · R017, R027, R032, R099, R104, R110, R123

## F07 · Customer economics

> Will the next customer cohort repay its acquisition cost?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

Customer economics require a survival curve and a cash contribution path. [R049](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/competitive-strategy.md#r049) and [R142](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/competitive-strategy.md#r142) explain why existing relationships and the cost of winning future customers deserve separate treatment.

##### Evidence to gather

Customers acquired by vintage, fully loaded acquisition spending, retention or survival by age, contribution net of fulfilment and ongoing service, incremental investment, overhead and a consistent discount rate.

##### Calculation

Expected cohort value per new customer = sum over years of survival probability × cash contribution conditional on being active / (1 + required return) raised to that year, less acquisition cost at entry. Discount future cohorts again to today. Reconcile company value after unallocated overhead and shared reinvestment.

##### Decision rule

If reported retention is measured in rupees, separate price, expansion, downgrades and customer departures. With only sales and a retention percentage, request customer counts, acquisition cost and cash contribution by cohort. Withhold payback and customer value. For example, ₹100 growing to ₹105 could mean the same ten customers spent 5% more, or seven survivors each spent ₹15. If two periods of complete cash data are observed, publish the value of those periods and the extra contribution needed to break even. Treat later periods as scenarios.

##### Worked example

A customer costs ₹800 today. Year-end conditional contributions of ₹600 and ₹500 with survival of 90% and 70% are worth ₹490.91 and ₹289.26 at 10%. The two-year shortfall is ₹19.83. A further expected ₹26.40 at the end of year three closes it, before shared overhead.

**Watch for** · When contributions are already averaged across the original cohort, applying survival again double counts churn. A positive customer value before shared costs cannot by itself establish positive company value.

##### Checks before relying on the result

- [ ] Name the customer, acquisition event and exact survival denominator.
- [ ] Include failed customers, attributable servicing costs and the bridge to shared cash needs.

**Start with** · [R049](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/competitive-strategy.md#r049) · [R142](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/competitive-strategy.md#r142) · [R147](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/cash-flow-and-accounting.md#r147)

**Reading IDs** · R049, R142

## F08 · Investment and acquisitions

> Should capital go into a project, a takeover or back to owners?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

[R175](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R175-capital-allocation.md) places every use of funds against its alternatives. [R006](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/capital-allocation.md#r006) and [R125](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/capital-allocation.md#r125) focus on the economic benefit the buyer retains after paying for control. Financing terms can change who receives the benefit.

##### Evidence to gather

Five-year sources and uses, cash and shares issued, assumed claims, target standalone value on a consistent date, integration spending, incremental after-tax cash flows, timing, execution probability and the best alternative project.

##### Calculation

Project NPV = discounted incremental after-tax cash flows less initial outlay. Buyer NPV = present value of incremental synergies net of leakage − premium over standalone value − present value of integration costs. Keep every amount on the same claim basis. For stock financing, compare value per continuing share before and after the exchange.

##### Decision rule

If the bid needs savings, solve for annual savings at zero NPV. Delay the first saving and haircut the probability of success. If internal expansion earns more on the same risk-adjusted basis, explain any decision to acquire. Include debt service capacity and liquidity.

##### Worked example

A ₹120 crore premium plus ₹30 crore upfront integration expense requires ₹39.57 crore of annual after-tax savings over five year-end payments at 10%. A one-year delay with five payments raises the hurdle to ₹43.53 crore. A ₹40 crore plan now falls short.

**Watch for** · EPS accretion can result from funding terms alone. Avoid subtracting the target’s standalone business twice, counting savings already in its forecast, or treating one-off disposals as recurring cash.

##### Checks before relying on the result

- [ ] Compare the bid with a clean standalone value and a named alternative use of capital.
- [ ] Assign a date and owner to each material synergy and test a delayed start.

**Start with** · [R006](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/capital-allocation.md#r006) · [R125](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/capital-allocation.md#r125) · [R175](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R175-capital-allocation.md)

**Reading IDs** · R006, R070, R072, R092, R095, R101, R119, R121, R125, R156, R175

## F09 · Distributions and dilution

> Did continuing shareholders gain from the payout?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

Distribution changes cash and claims. [R150](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/capital-allocation.md#r150) examines transfers between owners. [R159](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/cash-flow-and-accounting.md#r159) and [R169](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/capital-allocation.md#r169) make gross repurchases difficult to interpret when shares also fund compensation.

##### Evidence to gather

Pre-distribution intrinsic equity value including distributable cash, actual purchase price, executed shares, new grants, exercise proceeds, other issuance and incremental financing costs.

##### Calculation

With a cash-only purchase, residual value per share = (pre-deal equity value − cash spent) / (opening shares − shares retired). Compare it with pre-deal value per share. Add issuance proceeds and shares consistently for a combined bridge. Track cash payouts and changes in diluted ownership separately.

##### Decision rule

If underfunded projects or debt obligations require the cash, model that forgone value first. If the operation merely offsets issuance, show the cost of maintaining ownership. For a dividend, compare the cash received plus ex-dividend value.

##### Worked example

Equity worth ₹1,000 crore including cash has 10 crore shares. Spending ₹160 crore to retire 2 crore shares at ₹80 leaves ₹105 per share versus ₹100 initially. Spending the same amount at ₹125 leaves roughly ₹96.33 per share under unchanged operating assumptions.

**Watch for** · A repurchase authorisation is an option to act. Use executed amounts. A rising EPS number cannot establish a transfer to continuing owners. Count an employee award once across claims and future service costs.

##### Checks before relying on the result

- [ ] Reconcile opening and closing shares to issuance, retirement and award exercises.
- [ ] Show the continuing holder’s outcome at purchase prices above and below estimated value.

**Start with** · [R150](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/capital-allocation.md#r150) · [R077](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/capital-allocation.md#r077) · [R159](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/cash-flow-and-accounting.md#r159)

**Reading IDs** · R007, R009, R047, R057, R077, R090, R113, R150, R163, R169

## F10 · Claims and cost of capital

> What cash flows and capital providers belong together?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

Discount a claim at a rate reflecting the risk and currency of that claim. [R157](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/risk-and-probability.md#r157) informs the cost of capital and [R167](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/valuation-and-expectations.md#r167) explains how multiples conceal fundamental differences. The detailed claims bridge is a project convention.

##### Evidence to gather

Dated price and closing share count, minority and preferred claims, debt and leases, non-operating assets, operating cash policy, marginal tax benefit, target market weights and comparable financing risk.

##### Calculation

Operating EV = ordinary equity market value + debt + preferred claims + non-controlling interests + other senior claims − excess cash − separately valued non-operating holdings. Include a lease liability only under a compatible treatment. In a two-source model WACC = equity weight × equity cost + debt weight × debt cost × (1 − usable tax rate). Add other material sources explicitly.

##### Decision rule

Use an INR nominal rate for INR nominal operating cash flows. Match consolidated EBIT or EBITDA to consolidated EV. For associates included only below EBIT, value the stake separately. For a bank switch to [F17](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/lenders.md). If the company uses equity value multiples, use earnings attributable to ordinary owners.

##### Worked example

At ₹200 per share and 5 crore shares, equity is ₹1,000 crore. Add ₹250 crore debt and ₹30 crore minority claims and remove ₹80 crore excess cash to get ₹1,200 crore EV. Separately, an illustrative target mix of 80% equity at 12% and 20% debt at 8% with a 25% usable shield gives 10.8%.

**Watch for** · Record the ownership percentage, valuation date, tax leakage and whether outside equity is a market estimate or a book proxy. A 40% outside interest carried at ₹100 crore but worth ₹600 crore would understate operating EV by ₹500 crore if the book amount were used. A negative accounting balance needs a separate sensitivity. The closing share count and price must use the same split basis. EBITDA can hide replacement costs. Avoid subtracting all cash when the business needs working liquidity or counting debt and leases twice.

##### Checks before relying on the result

- [ ] Show an explicit equity-to-enterprise bridge and reverse it to price per share.
- [ ] Match date, inflation convention, leverage, tax shield, operating perimeter and currency.

**Start with** · [R157](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/risk-and-probability.md#r157) · [R131](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R131-what-does-an-ev-ebitda-multiple-mean.md) · [R167](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/valuation-and-expectations.md#r167)

**Reading IDs** · R050, R083, R087, R131, R157, R166, R167

## F11 · Price-implied expectations

> What would have to be true for this price to work?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

Price constrains combinations of growth, returns and duration. [R078](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R078-the-importance-of-expectations.md) frames the expectations question. [R002](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R002-competitive-advantage-period.md) and [R178](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R178-competitive-advantage-period.md) illustrate how sensitive implied horizons are to the treatment of competitive advantage after the forecast.

##### Evidence to gather

An enterprise value from F10, normalised year-one NOPAT, a positive WACC, a prospective return on new investment, investment years and an explicit continuing regime. Distinguish historical reference prices from live data.

##### Calculation

In the desk model year-one NOPAT equals N. For years t = 1 to H, profit is N × (1 + g)^(t−1). Invest g / r of each year’s profit at year-end for next year’s growth. Discount the remainder at WACC. At H add N × (1 + g)^H / WACC discounted back H years. This is a flat-profit perpetuity after H. It preserves the ending profit level.

##### Decision rule

For an internally funded expansion with r above WACC, test g from zero to r and solve only if the target lies inside the attainable value range. Show the endpoints, implied reinvestment, terminal share and price recovered. Repeat at a different duration and at a different return. If r equals WACC, every feasible path is worth N / WACC. Any other target is impossible. If r falls below WACC, more growth reduces value. Here the fully reinvested path sets the lower bound.

##### Worked example

For DMart’s retrospective ₹3,956.80 reference, 20 investment years at 25% incremental return and 11% WACC require about 24.04% annual profit growth. About 97.2% of model EV comes from continuing value. At 12% WACC the target exceeds the model’s fully reinvested upper bound.

For a hypothetical company with ₹100 crore of year-one profit, an eight-year investment period, a 4% return on new capital and 10% WACC, no growth is worth ₹1,000 crore. Reinvesting 58.23% each year implies 2.33% growth and reproduces ₹800 crore. Ask what could compel that spending and whether existing profit might fall instead. A permanent drop in normalised profit to ₹80 crore with no further growth also gives ₹800 crore. Price alone cannot distinguish these explanations.

**Watch for** · Existing excess returns can persist even with flat profit. Stress erosion of existing cash flows separately. If the price is missing, test an operating break-even condition. If cash flows are negative, use explicit funding and unit scenarios until a normalised base is defensible.

##### Checks before relying on the result

- [ ] Reprice the original equity after solving and reconcile timing to the first investment.
- [ ] Report a second path, the economic scale it requires and the terminal dependence.

**Start with** · [R078](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R078-the-importance-of-expectations.md) · [R002](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R002-competitive-advantage-period.md) · [R059](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R059-common-errors-in-dcf-models.md) · [R178](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R178-competitive-advantage-period.md)

**Reading IDs** · R025, R028, R030, R059, R078, R136, R144, R178, R180

## F12 · Base rates and updating

> How unusual is the forecast, and what evidence should move it?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

Begin with outcomes for a relevant group selected before viewing the target answer. [R118](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/base-rates-and-forecasting.md#r118) and [R179](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R179-bayes-and-base-rates-2-0.md) show how scale and the reference class affect plausibility. An update should measure evidence conditional on each alternative.

##### Evidence to gather

A precise event, starting date, forecast horizon, starting size band, geography, nominal or real growth, acquisition convention, cohort count including exits, and a signal with conditional frequencies.

##### Calculation

Prior probability = favourable outcomes / eligible cases with a stated treatment of missing outcomes. For event A and signal S, posterior = P(S given A) × P(A) divided by that term plus P(S given no A) × (1 − P(A)). Record both conditional frequencies and their origin.

##### Decision rule

If Indian peer history is thin, broaden one criterion at a time and report sensitivity. If the resulting cohort answers a different question, leave the historical probability blank. Correlated signals need joint or sequential conditional probabilities.

##### Worked example

In a hypothetical cohort, 20 of 100 firms clear a sales hurdle. A signal appears in 12 winners and 16 of the other 80. Among firms with the signal the success rate is 12 / 28 = 42.86%. The signal changes the prior of 20% without making success more likely than failure.

**Watch for** · A disappearing firm can be acquired, fail or fall outside the observation window. Use one prespecified rule for each. Public US distributions cannot by themselves establish a probability for an Indian private firm.

##### Checks before relying on the result

- [ ] Record eligibility, denominator, missing cases, horizon and starting scale before updating.
- [ ] Show the frequency table, conditional evidence and the change under an alternative cohort.

**Start with** · [R118](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/base-rates-and-forecasting.md#r118) · [R179](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R179-bayes-and-base-rates-2-0.md) · [R044](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/base-rates-and-forecasting.md#r044)

**Reading IDs** · R044, R079, R102, R105, R107, R118, R129, R143, R177, R179

## F13 · Scenarios, flexibility and loss

> Which outcomes matter most, and when can management change course?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

Outcome size matters alongside frequency. [R172](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/risk-and-probability.md#r172) and [R034](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/risk-and-probability.md#r034) motivate a probability-weighted view. [R016](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/valuation-and-expectations.md#r016) and [R140](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/valuation-and-expectations.md#r140) add flexibility when management can wait, decline or expand after learning something valuable.

##### Evidence to gather

Mutually exclusive scenarios covering the material outcomes, probability basis, cash flows, debt maturities, optional investment dates, conditional costs and restrictions on action.

##### Calculation

For comparable present values, expected value = sum of probability × value by state. In two states with values L and U, the favourable probability required to justify price P is (P − L) / (U − L). A staged project at the choice date contributes the greater of zero and incremental benefit less exercise cost only if refusal is feasible.

##### Decision rule

If probabilities lack support, solve for the break-even probability and report the feasible range. If price lies outside both states, the set cannot explain the price. If creditors can force an early sale, value that path before averaging.

##### Worked example

With downside ₹60, upside ₹160 and price ₹120 per share, the favourable state must have 60% weight on this discounted basis. A 55% weight gives ₹115. If an equity raise reduces the downside to ₹40, the threshold rises to 66.67%.

**Watch for** · Use a common valuation date and consistent treatment of risk. Separate probability weighting from a second haircut for the same event. An option already reflected in state cash flows cannot be added again.

##### Checks before relying on the result

- [ ] Check the full probability mass, funding survival and dilution in the worst state.
- [ ] State the decision date and the specific right that makes flexibility valuable.

**Start with** · [R172](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/risk-and-probability.md#r172) · [R034](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/risk-and-probability.md#r034) · [R016](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/valuation-and-expectations.md#r016) · [R140](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/valuation-and-expectations.md#r140)

**Reading IDs** · R012, R016, R033, R034, R036, R040, R058, R061, R067, R069, R130, R140, R172, R173

## F14 · Market structure and edge

> Why might a different interpretation be worth acting on?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

[R132](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/market-structure.md#r132) and [R176](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/market-structure.md#r176) ask who disagrees and why. Classify the potential difference as behavioural, analytical, informational or technical. [R181](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/market-structure.md#r181) shows why a diverse market can be difficult to outguess.

##### Evidence to gather

A dated price, alternative price-consistent forecasts, plausible holder mandates, benchmark constraints, market liquidity and a legally public observation that could resolve the disagreement.

##### Calculation

Write an expectations bridge for the strongest opposing case. Estimate benefit after implementation costs using comparable state values. In a liquidity stress, estimated exit days = units to exit / (stressed daily volume × feasible participation share), assuming positive volume. A halted market has no finite exit estimate.

##### Decision rule

If the only difference is a longer horizon, identify funding that permits waiting. If forced selling is the thesis, specify the rule, timing, likely quantity and observable evidence. Without a credible opposing case, label the variant view unsubstantiated.

##### Worked example

Exiting 3 lakh hypothetical shares at 10% of 5 lakh daily volume requires six trading days. If volume halves and participation falls to 5%, the estimate becomes 24 days. A price gap that appears attractive at ordinary volumes might be inaccessible.

**Watch for** · The party on the other side may have better information or different objectives. A crowded trade is a risk description. It does not by itself predict a reversal.

##### Checks before relying on the result

- [ ] Identify a participant, a constraint or disagreement, and the strongest reason they may be right.
- [ ] Estimate entry and exit costs under stress and specify how the disagreement could resolve.

**Start with** · [R132](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/market-structure.md#r132) · [R176](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/market-structure.md#r176) · [R181](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/market-structure.md#r181)

**Reading IDs** · R004, R013, R020, R023, R024, R038, R051, R052, R053, R097, R098, R122, R126, R132, R133, R135, R138, R161, R168, R176, R181, R182

## F15 · Decision quality

> Would this decision earn the same grade after a different outcome?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

[R084](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R084-outcome-bias-and-the-interpreter.md) separates the information available at the decision date from the eventual result. [R134](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/decisions-and-behaviour.md#r134) distinguishes systematic error from missing information and inconsistent judgment. Each problem calls for a different intervention.

##### Evidence to gather

A timestamped event definition, probability, source set, opposing case, estimate before discussion, review date, resolution rule and a comparison forecast.

##### Calculation

Binary Brier loss = (probability − outcome)^2, with outcome 1 if the event happens and 0 otherwise. Average over comparable resolved forecasts. Compare with a contemporaneous baseline. Lower loss indicates better probability forecasts over that sample.

##### Decision rule

If repeated misses have the same sign, test a bias correction. If evaluators disagree on identical data, use independent estimates and a common rubric. If both groups miss a new driver, improve the evidence set. Keep the original entry when updating.

##### Worked example

A 70% forecast of a defined store opening scores 0.09 if it happens and 0.49 otherwise. A single miss does not establish poor calibration. Compare a series of similarly timed forecasts with the same baseline and score the reasoning before revealing outcomes.

**Watch for** · A correct call can still depend on bad evidence. A stock-price increase may occur for reasons unrelated to the forecast. Never redefine the event after resolution or silently drop unresolved outcomes.

##### Checks before relying on the result

- [ ] Save the decision, alternatives, probability basis and an observable reversal condition.
- [ ] Set a review date and score the process separately from the event and share-price result.

**Start with** · [R084](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R084-outcome-bias-and-the-interpreter.md) · [R134](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/decisions-and-behaviour.md#r134) · [R148](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/decisions-and-behaviour.md#r148)

**Reading IDs** · R003, R010, R035, R041, R043, R045, R055, R062, R063, R064, R065, R075, R084, R088, R093, R096, R100, R106, R109, R117, R134, R148, R158, R164

## F16 · Management and incentives

> Does the organisation reward behaviour that compounds value?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

Allocation results reflect both skill and luck. [R074](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/decisions-and-behaviour.md#r074) examines incentives, [R111](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/skill-and-luck.md#r111) the usefulness of measures and [R108](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/capital-allocation.md#r108) the governing objective. Credible assessment links a controllable action to future economic results.

##### Evidence to gather

Compensation metrics, vesting and clawback terms, unit-level budgets and outcomes, board approvals, related-party arrangements, promoter pledges when relevant, and comparable cycle data.

##### Calculation

For each paid metric write its definition, horizon and cheapest way to improve it at owners’ expense. Compare persistence across periods and predictive ability for a later economic result. Track promised versus realised project returns by decision vintage.

##### Decision rule

If targets reward revenue, test discounting and receivables. If bonuses reward EPS, test buybacks and financing. If return targets invite underinvestment, inspect maintenance, customer retention and the pipeline of rejected projects. Look for independent oversight in conflicts.

##### Worked example

A manager meets a 15% sales target while receivable days rise from 45 to 65. At annual credit sales of ₹730 crore, twenty additional days tie up about ₹40 crore at a steady daily run rate. At 10% that costs ₹4 crore annually before any bad debt.

**Watch for** · Growth, collection seasonality or a change in payment mix can also raise receivable days. Check comparable periods, ageing and subsequent receipts before attributing behaviour to incentives.

##### Checks before relying on the result

- [ ] Trace a named incentive to a decision, a possible distortion and an independent check.
- [ ] Compare several resolved investment vintages against information and alternatives available at approval.

**Start with** · [R074](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/decisions-and-behaviour.md#r074) · [R111](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/skill-and-luck.md#r111) · [R108](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/capital-allocation.md#r108)

**Reading IDs** · R046, R056, R060, R073, R074, R076, R080, R086, R094, R103, R108, R111, R115, R127, R128, R145

## F17 · Banks and other lenders

> Does the lender earn enough for the equity its risks require?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

[R154, p. 27](https://www.morganstanley.com/im/publication/insights/articles/article_returnoninvestedcapital.pdf#page=27) treats financing as part of banking operations and uses equity returns for financial firms. Our residual-income calculation extends this principle. It requires its own evidence on equity movements and risk capacity. [R160](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/returns-and-growth.md#r160) excludes financial firms from its industrial comparison.

##### Evidence to gather

Profit attributable to common equity, like-for-like opening and closing common book equity, net interest margin basis, expected credit costs, risk-weighted assets, regulatory and internal buffers, and cost of equity.

##### Calculation

Historical ROE = attributable profit / average comparable equity. Forecast residual income in year t = profit available to common owners − equity cost × opening common equity. With consistent clean-surplus accounting, equity value = opening book + discounted future residual income including the tail. Reconcile distributions, fresh issues and other comprehensive income explicitly.

##### Decision rule

Check that opening book plus earnings and net share issues, less dividends and adjusted for other equity movements, equals reported closing common book. If any material movement is unexplained, withhold the equity estimate. When earnings or capital contain exceptional items, show both reported and normalised paths. Compare CET1 only with a matched CET1 threshold. Analyse total capital separately. For a non-bank lender use its own applicable funding and capital rules. For an insurer stop and obtain underwriting, reserves and solvency evidence.

##### Worked example

HDFC Bank’s FY26 standalone ₹74,671.29 crore against ₹5,27,987.61 crore average paid-up capital plus reserves gives 14.14%. The historical surplus at an assumed 13% is ₹6,033 crore. For a forward example, ₹15 crore profit on ₹100 crore opening equity at a 13% charge produces ₹2 crore residual income.

Suppose profits remain ₹15 crore in year two. Dividends of ₹5 crore and ₹4 crore and no other book movements leave ₹110 crore and ₹121 crore at the two year-ends. Year two earns ₹0.70 crore above the charge. With zero excess returns thereafter, opening book plus discounted residuals gives ₹102.32 crore. Discounting ₹5 crore in year one and ₹125 crore in year two gives the same amount. The ₹121 crore closing book belongs only in the second calculation.

**Watch for** · A two-date average can differ from the issuer’s reported convention. Never substitute the historical average for opening equity in a forward model. Test distribution capacity against growth, losses and buffers. Industrial EV and WACC shortcuts are inappropriate here.

##### Checks before relying on the result

- [ ] Use matching equity and profit, compare credit vintages and identify the exact funding denominator.
- [ ] Separate historical ROE, forward opening-book charges and each capital ratio with its own requirement.

**Start with** · [R157](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/risk-and-probability.md#r157) · [R160](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/returns-and-growth.md#r160) · [R166](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/capital-allocation.md#r166)

**Reading IDs** · 

## F18 · Segments and lifecycle

> Where does a group create value, and what belongs to the parent?

[Choose a different method](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/index.md) · [Formula reference](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/formulas.md) · [Worksheet](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/frameworks/worksheet.md)

##### Principle

A group can contain businesses of different maturity and risk. [R116](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/competitive-strategy.md#r116) maps the industry profit pool, while [R153](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/competitive-strategy.md#r153) highlights market boundaries. Our group extension separates segment value, common costs and claims before comparing with the quoted parent.

##### Evidence to gather

Segment revenue, EBIT, capital, geography weights, intercompany flows, ownership, associate and listed stake values, recurring parent costs, holding debt, tax leakage and minority claims.

##### Calculation

Segment economic profit = NOPAT − matched capital cost × average segment IC. For a weighted margin, apply current segment margins to prior revenue weights, then switch to current weights. For parent equity add the operating EVs net of matching unit claims to the owned equity values of lenders and other stakes. Deduct unallocated costs at present value and outstanding parent obligations once.

##### Decision rule

If a group mixes a bank with an industrial business, value the bank on equity and the industrial business on operating EV. If only segment margins are disclosed, provide a margin bridge and withhold segment ROIC. Reconcile every perimeter change and allocation residual. If the group also owns a material insurer, stop at the subtotal until underwriting, reserves and solvency support a separate value. Never assign zero to a missing stake.

##### Worked example

Titan jewellery’s Q4 decline of about 100 basis points splits into approximately 49.5 from within-geography margins, 50.0 from changed weights and 0.8 from rounding. For a separate group illustration, ₹500 crore operating EV less ₹80 crore unit debt, plus a 60% stake in ₹200 crore lender equity less ₹20 crore parent costs at present value, gives ₹520 crore. The same result follows from including ₹200 crore of lender equity and deducting the outside owners’ ₹80 crore once. Deducting it again after using ₹120 crore would understate the result by ₹80 crore.

**Watch for** · If using 100% of a subsidiary’s value deduct the outside owners’ claims. If using a proportionate equity stake, omit a second minority deduction. A consolidated margin change cannot isolate an undisclosed acquisition EBIT.

##### Checks before relying on the result

- [ ] Reconcile segment totals, corporate costs, stakes and claims to the group and explain eliminations.
- [ ] Stress each segment’s maturity and hurdle separately and flag every material unvalued component.

**Start with** · [R116](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/competitive-strategy.md#r116) · [R153](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/field-guide/competitive-strategy.md#r153) · [R175](https://github.com/vinayapm2027/mauboussin-investing/blob/a0b807354bbf32ffa9b08a9a7422c535b7197319/knowledge/notes/R175-capital-allocation.md)

**Reading IDs** · R029, R089, R116, R124, R151
