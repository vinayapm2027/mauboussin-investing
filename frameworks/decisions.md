# F15 · Decision quality

> Would this decision earn the same grade after a different outcome?

[Choose a different method](index.md) · [Formula reference](formulas.md) · [Worksheet](worksheet.md)

## Principle

[R084](../knowledge/notes/R084-outcome-bias-and-the-interpreter.md) separates the information available at the decision date from the eventual result. [R134](../knowledge/field-guide/decisions-and-behaviour.md#r134) distinguishes systematic error from missing information and inconsistent judgment. Each problem calls for a different intervention.

## Evidence to gather

A timestamped event definition, probability, source set, opposing case, estimate before discussion, review date, resolution rule and a comparison forecast.

## Calculation

Binary Brier loss = (probability − outcome)^2, with outcome 1 if the event happens and 0 otherwise. Average over comparable resolved forecasts. Compare with a contemporaneous baseline. Lower loss indicates better probability forecasts over that sample.

## Decision rule

If repeated misses have the same sign, test a bias correction. If evaluators disagree on identical data, use independent estimates and a common rubric. If both groups miss a new driver, improve the evidence set. Keep the original entry when updating.

## Worked example

A 70% forecast of a defined store opening scores 0.09 if it happens and 0.49 otherwise. A single miss does not establish poor calibration. Compare a series of similarly timed forecasts with the same baseline and score the reasoning before revealing outcomes.

**Watch for** · A correct call can still depend on bad evidence. A stock-price increase may occur for reasons unrelated to the forecast. Never redefine the event after resolution or silently drop unresolved outcomes.

## Checks before relying on the result

- [ ] Save the decision, alternatives, probability basis and an observable reversal condition.
- [ ] Set a review date and score the process separately from the event and share-price result.

## Research and applications

**Start with** · [R084](../knowledge/notes/R084-outcome-bias-and-the-interpreter.md) · [R134](../knowledge/field-guide/decisions-and-behaviour.md#r134) · [R148](../knowledge/field-guide/decisions-and-behaviour.md#r148)

**Company applications** · [DMart](../examples/dmart.md)

**Primary reading list** · [R003](../knowledge/field-guide/investment-process.md#r003) · [R010](../knowledge/field-guide/investment-process.md#r010) · [R035](../knowledge/field-guide/investment-process.md#r035) · [R041](../knowledge/field-guide/decisions-and-behaviour.md#r041) · [R043](../knowledge/field-guide/decisions-and-behaviour.md#r043) · [R045](../knowledge/field-guide/decisions-and-behaviour.md#r045) · [R055](../knowledge/field-guide/decisions-and-behaviour.md#r055) · [R062](../knowledge/field-guide/decisions-and-behaviour.md#r062) · [R063](../knowledge/field-guide/market-structure.md#r063) · [R064](../knowledge/field-guide/investment-process.md#r064) · [R065](../knowledge/field-guide/decisions-and-behaviour.md#r065) · [R075](../knowledge/field-guide/investment-process.md#r075) · [R084](../knowledge/notes/R084-outcome-bias-and-the-interpreter.md) · [R088](../knowledge/field-guide/decisions-and-behaviour.md#r088) · [R093](../knowledge/field-guide/decisions-and-behaviour.md#r093) · [R096](../knowledge/field-guide/decisions-and-behaviour.md#r096) · [R100](../knowledge/field-guide/decisions-and-behaviour.md#r100) · [R106](../knowledge/field-guide/decisions-and-behaviour.md#r106) · [R109](../knowledge/field-guide/decisions-and-behaviour.md#r109) · [R117](../knowledge/field-guide/investment-process.md#r117) · [R134](../knowledge/field-guide/decisions-and-behaviour.md#r134) · [R148](../knowledge/field-guide/decisions-and-behaviour.md#r148) · [R158](../knowledge/field-guide/base-rates-and-forecasting.md#r158) · [R164](../knowledge/field-guide/base-rates-and-forecasting.md#r164)
