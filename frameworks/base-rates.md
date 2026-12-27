# F12 · Base rates and updating

> How unusual is the forecast, and what evidence should move it?

[Choose a different method](index.md) · [Formula reference](formulas.md) · [Worksheet](worksheet.md)

## Principle

Begin with outcomes for a relevant group selected before viewing the target answer. [R118](../knowledge/field-guide/base-rates-and-forecasting.md#r118) and [R179](../knowledge/notes/R179-bayes-and-base-rates-2-0.md) show how scale and the reference class affect plausibility. An update should measure evidence conditional on each alternative.

## Evidence to gather

A precise event, starting date, forecast horizon, starting size band, geography, nominal or real growth, acquisition convention, cohort count including exits, and a signal with conditional frequencies.

## Calculation

Prior probability = favourable outcomes / eligible cases with a stated treatment of missing outcomes. For event A and signal S, posterior = P(S given A) × P(A) divided by that term plus P(S given no A) × (1 − P(A)). Record both conditional frequencies and their origin.

## Decision rule

If Indian peer history is thin, broaden one criterion at a time and report sensitivity. If the resulting cohort answers a different question, leave the historical probability blank. Correlated signals need joint or sequential conditional probabilities.

## Worked example

In a hypothetical cohort, 20 of 100 firms clear a sales hurdle. A signal appears in 12 winners and 16 of the other 80. Among firms with the signal the success rate is 12 / 28 = 42.86%. The signal changes the prior of 20% without making success more likely than failure.

**Watch for** · A disappearing firm can be acquired, fail or fall outside the observation window. Use one prespecified rule for each. Public US distributions cannot by themselves establish a probability for an Indian private firm.

## Checks before relying on the result

- [ ] Record eligibility, denominator, missing cases, horizon and starting scale before updating.
- [ ] Show the frequency table, conditional evidence and the change under an alternative cohort.

## Research and applications

**Start with** · [R118](../knowledge/field-guide/base-rates-and-forecasting.md#r118) · [R179](../knowledge/notes/R179-bayes-and-base-rates-2-0.md) · [R044](../knowledge/field-guide/base-rates-and-forecasting.md#r044)

**Company applications** · [DMart](../examples/dmart.md)

**Primary reading list** · [R044](../knowledge/field-guide/base-rates-and-forecasting.md#r044) · [R079](../knowledge/field-guide/decisions-and-behaviour.md#r079) · [R102](../knowledge/field-guide/decisions-and-behaviour.md#r102) · [R105](../knowledge/field-guide/base-rates-and-forecasting.md#r105) · [R107](../knowledge/field-guide/base-rates-and-forecasting.md#r107) · [R118](../knowledge/field-guide/base-rates-and-forecasting.md#r118) · [R129](../knowledge/field-guide/base-rates-and-forecasting.md#r129) · [R143](../knowledge/field-guide/base-rates-and-forecasting.md#r143) · [R177](../knowledge/field-guide/base-rates-and-forecasting.md#r177) · [R179](../knowledge/notes/R179-bayes-and-base-rates-2-0.md)
