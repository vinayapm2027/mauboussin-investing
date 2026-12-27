"""Offline retrieval and calculations. Python 3.9+, no external dependencies."""
import json
import math
import re
import sys
from pathlib import Path

LIB = Path(__file__).resolve().parents[1] / "references"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def finite(*xs):
    require(all(type(x) in (int, float) and math.isfinite(x) for x in xs),
            "Supply finite numbers. Do not replace missing evidence with zero.")


def lookup(kind):
    text = (LIB / (kind + ".md")).read_text(encoding="utf-8")
    entries = re.split(r"^## ([A-Z0-9]+) · ", text, flags=re.M)
    return dict(zip(entries[1::2], entries[2::2]))


def read(code):
    code = code.upper()
    kind = "methods" if re.fullmatch(r"F\d\d", code) else (
        "readings" if re.fullmatch(r"R\d{3}", code) else "cases")
    entry = lookup(kind).get(code)
    require(entry, "No entry for " + code)
    return "## " + code + " · " + entry.strip()


def returns(profit, sales, opening, closing, rate=None, earliest=None,
            previousProfit=None, uncertainty=0):
    finite(profit, sales, opening, closing, uncertainty)
    require(sales > 0 and uncertainty >= 0, "Check sales and capital uncertainty")
    if rate is not None:
        finite(rate)
        require(rate >= 0, "Check rate")
    avg = opening / 2 + closing / 2
    floor = max(uncertainty, 1e-6 * max(sales, abs(opening), abs(closing)))
    ok = min(opening, closing) > 0 and avg > floor
    lag = None
    if earliest is not None and previousProfit is not None:
        finite(earliest, previousProfit)
        change = opening - earliest
        if min(earliest, opening) > 0 and change > max(uncertainty, 1e-6 * max(opening, earliest)):
            lag = (profit - previousProfit) / change
    return dict(margin=profit / sales, average=avg, floor=floor,
                turnover=sales / avg if ok else None, roic=profit / avg if ok else None,
                economicProfit=profit - rate * avg if ok and rate is not None else None,
                lagged=lag, warning=None if ok else "Unstable capital base")


def bridge(price, shares, debt, preferred, minorities, other, cash, stakes, minorityBasis=None):
    finite(price, shares, debt, preferred, minorities, other, cash, stakes)
    require(min(price, shares) > 0 and min(debt, preferred, other, cash, stakes) >= 0,
            "Check equity, currency and claim signs")
    require(not minorities or minorityBasis in ("market", "book-proxy"),
            "Declare minorityBasis as market or book-proxy")
    require(minorities >= 0 or minorityBasis == "book-proxy", "Check negative market claim")
    adjustment = debt + preferred + minorities + other - cash - stakes
    return dict(equity=price * shares, adjustment=adjustment,
                enterprise=price * shares + adjustment,
                warning="Test proxy against market value" if minorityBasis == "book-proxy" else None)


def reverse(profit, enterprise, rate, incremental, years):
    """Solve one growth rate using the closed-form PV of annual distributions."""
    finite(profit, enterprise, rate, incremental)
    require(min(profit, enterprise, rate, incremental) > 0 and type(years) is int
            and 1 <= years <= 100, "Require positive inputs and 1 to 100 whole years")
    flat = profit / rate

    def value(g):
        logq = math.log1p(g) - math.log1p(rate)
        annuity = years if not logq else math.expm1(years * logq) / math.expm1(logq)
        tail = flat * math.exp(years * logq)
        total = profit * (1 - g / incremental) * annuity / (1 + rate) + tail
        finite(total, tail)
        require(min(total, tail) > 0, "Rescale the calculation")
        return total, tail

    full = value(incremental)[0]
    low, high = sorted([flat, full])
    bounds = dict(low=low, high=high, growth=None)
    near = lambda a, b: math.isclose(a, b, rel_tol=1e-12)
    if (enterprise < low and not near(low, enterprise)) or (
            enterprise > high and not near(high, enterprise)):
        return dict(bounds, status="out-of-range")
    if math.isclose(flat, full, rel_tol=1e-10):
        return dict(bounds, status="indeterminate")
    a, b = 0.0, incremental
    if near(flat, enterprise):
        g = a
    elif near(full, enterprise):
        g = b
    else:
        for _ in range(100):
            mid = a + (b - a) / 2
            if mid in (a, b):
                break
            if (value(mid)[0] < enterprise) == (full > flat):
                a = mid
            else:
                b = mid
        g = min([a, b], key=lambda x: abs(value(x)[0] - enterprise))
    total, tail = value(g)
    if not math.isclose(total, enterprise, rel_tol=1e-10):
        return dict(bounds, status="precision-limit")
    return dict(bounds, status="solved", growth=g, reinvestment=g / incremental,
                repriced=total, terminalShare=tail / total, scale=(1 + g)**years,
                tailProfit20pctLower=total - .20 * tail)


def lender(opening, rate, years, tailPVAtEnd):
    finite(opening, rate, tailPVAtEnd)
    require(opening > 0 and rate > 0 and isinstance(years, list) and years, "Check book and years")
    book, equity, other_way, discount = opening, opening, 0, 1
    schedule = []
    for i, row in enumerate(years, 1):
        require(type(row) is dict and set(row) <= {
            "profit", "dividend", "netIssue", "reportedClosing", "minimumBook"
        }, "Reconcile unsupported book movements first")
        profit, dividend, issue = (row[k] for k in ("profit", "dividend", "netIssue"))
        finite(profit, dividend, issue)
        require(dividend >= 0, "Check dividend")
        closing = book + profit - dividend + issue
        require(closing > 0, "Rebuild the loss and funding path")
        if "reportedClosing" in row:
            finite(row["reportedClosing"])
            require(math.isclose(row["reportedClosing"], closing, rel_tol=1e-9),
                    f"Period {i} implied closing book {closing:g} conflicts with supplied closing. Reconcile equity movements.")
        if "minimumBook" in row:
            finite(row["minimumBook"])
            require(0 <= row["minimumBook"] <= closing, "Capital floor failed")
        residual = profit - rate * book
        discount /= 1 + rate
        equity += discount * residual
        other_way += discount * (dividend - issue)
        schedule.append(dict(opening=book, residual=residual, closing=closing))
        book = closing
    equity += discount * tailPVAtEnd
    other_way += discount * (book + tailPVAtEnd)
    require(math.isclose(equity, other_way, rel_tol=1e-9, abs_tol=1e-9), "Equity methods disagree")
    return dict(equity=equity, distributionCheck=other_way, schedule=schedule,
                unverifiedBookPeriods=[i for i, r in enumerate(years, 1) if "reportedClosing" not in r],
                noCapitalFloorPeriods=[i for i, r in enumerate(years, 1) if "minimumBook" not in r])


def groups(units, parentClaims, parentCostPV, elimination):
    finite(parentClaims, parentCostPV, elimination)
    require(min(parentClaims, parentCostPV) >= 0 and isinstance(units, list) and units, "Check units and claims")
    missing, subtotal = [], -parentClaims - parentCostPV + elimination
    for unit in units:
        name = unit["name"]
        require(isinstance(name, str) and name.strip(), "Name the unit")
        if unit.get("kind") not in ("operating", "lender") or unit.get("owned") is None:
            missing.append(name)
            continue
        share = unit["owned"]
        finite(share)
        require(0 < share <= 1, "Check ownership")
        if unit["kind"] == "lender":
            require(set(unit) <= {"name", "kind", "owned", "equity"}, "Use lender common equity once")
            equity = unit.get("equity")
        else:
            require(set(unit) <= {"name", "kind", "owned", "enterprise", "netClaims"}, "Check operating claims")
            ev, claims = unit.get("enterprise"), unit.get("netClaims")
            equity = None
            if ev is not None and claims is not None:
                finite(ev, claims)
                equity = ev - claims
        if equity is None:
            missing.append(name)
        else:
            finite(equity)
            subtotal += share * equity
    return dict(coveredSubtotal=subtotal, unresolved=missing,
                parentEquity=None if missing else subtotal)


def bayes(prior, hit, falsePositive):
    finite(prior, hit, falsePositive)
    require(0 <= min(prior, hit, falsePositive) and max(prior, hit, falsePositive) <= 1, "Check probabilities")
    p = prior * hit + (1 - prior) * falsePositive
    return dict(posterior=prior * hit / p if p else None)


def scenarios(states):
    require(isinstance(states, list) and states, "Supply states")
    total = value = 0
    for row in states:
        w, v = row["weight"], row["value"]
        finite(w, v)
        require(0 <= w <= 1, "Invalid weight")
        total += w
        value += w * v
    require(abs(total - 1) < 1e-9, "Weights must sum to one")
    return dict(expectedValue=value)


OPS = dict(returns=returns, bridge=bridge, reverse=reverse, lender=lender,
           groups=groups, bayes=bayes, scenarios=scenarios)


def main(args):
    require(args, "Choose read, find, or " + ", ".join(OPS))
    action, *parts = args
    if action == "read":
        require(parts, "Supply one or more codes")
        print("\n\n".join(read(code) for code in parts))
    elif action == "find":
        require(parts, "Supply search terms")
        results = []
        for code, entry in lookup("readings").items():
            title = entry.splitlines()[0]
            if all(term.casefold() in title.casefold() for term in parts):
                results.append(code + " · " + title)
        print("\n".join(results) or "No matching title")
    else:
        require(action in OPS and len(parts) <= 1, "Choose one supported calculation and JSON object")
        data = json.loads(parts[0] if parts else sys.stdin.read())
        require(type(data) is dict, "Supply a JSON object")
        print(json.dumps(OPS[action](**data), allow_nan=False, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        main(sys.argv[1:])
    except (ValueError, KeyError, TypeError, OSError, ArithmeticError) as error:
        print(json.dumps(dict(status="withheld", reason=str(error))))
        sys.exit(2)
