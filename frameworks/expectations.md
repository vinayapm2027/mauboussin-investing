# F11 · Price-implied expectations

> What would have to be true for this price to work?

[Choose a different method](index.md) · [Formula reference](formulas.md) · [Worksheet](worksheet.md)

## Principle

Price constrains combinations of growth, returns and duration. [R078](../knowledge/notes/R078-the-importance-of-expectations.md) frames the expectations question. [R002](../knowledge/notes/R002-competitive-advantage-period.md) and [R178](../knowledge/notes/R178-competitive-advantage-period.md) illustrate how sensitive implied horizons are to the treatment of competitive advantage after the forecast.

## Evidence to gather

An enterprise value from F10, normalised year-one NOPAT, a positive WACC, a prospective return on new investment, investment years and an explicit continuing regime. Distinguish historical reference prices from live data.

## Calculation

In the desk model year-one NOPAT equals N. For years t = 1 to H, profit is N × (1 + g)^(t−1). Invest g / r of each year’s profit at year-end for next year’s growth. Discount the remainder at WACC. At H add N × (1 + g)^H / WACC discounted back H years. This is a flat-profit perpetuity after H. It preserves the ending profit level.

## Decision rule

For an internally funded expansion with r above WACC, test g from zero to r and solve only if the target lies inside the attainable value range. Show the endpoints, implied reinvestment, terminal share and price recovered. Repeat at a different duration and at a different return. If r equals WACC, every feasible path is worth N / WACC. Any other target is impossible. If r falls below WACC, more growth reduces value. Here the fully reinvested path sets the lower bound.

## Worked example

For DMart’s retrospective ₹3,956.80 reference, 20 investment years at 25% incremental return and 11% WACC require about 24.04% annual profit growth. About 97.2% of model EV comes from continuing value. At 12% WACC the target exceeds the model’s fully reinvested upper bound.

For a hypothetical company with ₹100 crore of year-one profit, an eight-year investment period, a 4% return on new capital and 10% WACC, no growth is worth ₹1,000 crore. Reinvesting 58.23% each year implies 2.33% growth and reproduces ₹800 crore. Ask what could compel that spending and whether existing profit might fall instead. A permanent drop in normalised profit to ₹80 crore with no further growth also gives ₹800 crore. Price alone cannot distinguish these explanations.

**Watch for** · Existing excess returns can persist even with flat profit. Stress erosion of existing cash flows separately. If the price is missing, test an operating break-even condition. If cash flows are negative, use explicit funding and unit scenarios until a normalised base is defensible.

## Checks before relying on the result

- [ ] Reprice the original equity after solving and reconcile timing to the first investment.
- [ ] Report a second path, the economic scale it requires and the terminal dependence.

## Research and applications

**Start with** · [R078](../knowledge/notes/R078-the-importance-of-expectations.md) · [R002](../knowledge/notes/R002-competitive-advantage-period.md) · [R059](../knowledge/notes/R059-common-errors-in-dcf-models.md) · [R178](../knowledge/notes/R178-competitive-advantage-period.md)

**Company applications** · [DMart](../examples/dmart.md) · [Costco](../examples/costco.md)

**Primary reading list** · [R028](../knowledge/field-guide/valuation-and-expectations.md#r028) · [R030](../knowledge/field-guide/valuation-and-expectations.md#r030) · [R059](../knowledge/notes/R059-common-errors-in-dcf-models.md) · [R078](../knowledge/notes/R078-the-importance-of-expectations.md) · [R136](../knowledge/field-guide/decisions-and-behaviour.md#r136) · [R144](../knowledge/field-guide/valuation-and-expectations.md#r144) · [R178](../knowledge/notes/R178-competitive-advantage-period.md) · [R180](../knowledge/field-guide/valuation-and-expectations.md#r180)

**Council evidence only** · [R025](../knowledge/field-guide/valuation-and-expectations.md#r025) · Verify the original before using a claim.
