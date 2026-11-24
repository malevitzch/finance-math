import pandas as pd


def decreasing_payment_schedule(principal, rate, periods):
    """Calculate a loan repayment schedule with equal principal payments"""
    if not isinstance(periods, int) or isinstance(periods, bool) or periods <= 0:
        raise ValueError("periods must be a positive integer")
    capital = principal / periods
    rows = [(0, 0, 0, 0, principal)]
    for period in range(1, periods + 1):
        interest = (principal - (period - 1) * capital) * rate
        balance = principal - period * capital if period < periods else 0.0
        rows.append((period, capital + interest, interest, capital, balance))
    return pd.DataFrame(
        rows, columns=["period", "payment", "interest", "principal", "balance"]
    )


def harmonogram_rat_malejacych(kapital, stopa, liczba_okresow):
    """Oblicz harmonogram spłat kredytu w ratach malejących"""
    return decreasing_payment_schedule(kapital, stopa, liczba_okresow)


def equal_payment_schedule(principal, rate, periods):
    """Calculate a loan repayment schedule with equal payments"""
    if not isinstance(periods, int) or isinstance(periods, bool) or periods <= 0:
        raise ValueError("periods must be a positive integer")
    if rate <= -1:
        raise ValueError("rate must be greater than -1")
    payment = (
        principal / periods
        if rate == 0
        else principal * rate / (1 - (1 + rate) ** -periods)
    )
    balance = principal
    rows = [(0.0, 0.0, 0.0, 0.0, balance)]
    for period in range(1, periods + 1):
        interest = balance * rate
        capital = payment - interest
        balance = balance - capital if period < periods else 0.0
        rows.append((period, payment, interest, capital, balance))
    return pd.DataFrame(
        rows, columns=["period", "payment", "interest", "principal", "balance"]
    )


def harmonogram_rat_rownych(kapital, stopa, liczba_okresow):
    """Oblicz harmonogram spłat kredytu w ratach równych"""
    return equal_payment_schedule(kapital, stopa, liczba_okresow)


def loan_payment(principal, rate, periods):
    """Calculate the equal loan payment for a rate per payment period"""
    if not isinstance(periods, int) or isinstance(periods, bool) or periods <= 0:
        raise ValueError("periods must be a positive integer")
    if rate <= -1:
        raise ValueError("rate must be greater than -1")
    if rate == 0:
        return principal / periods
    return principal * rate / (1 - (1 + rate) ** -periods)


def rata_kredytu(kapital, stopa, liczba_okresow):
    """Oblicz równą ratę kredytu przy stopie za okres spłaty"""
    return loan_payment(kapital, stopa, liczba_okresow)


def annual_percentage_rate(amount_received, repayments, times):
    """Calculate the annual loan rate from repayments including fees and times in years"""
    from scipy.optimize import brentq

    repayments, times = list(repayments), list(times)
    if amount_received <= 0 or not repayments or len(repayments) != len(times):
        raise ValueError("provide a positive amount and matching repayments and times")
    if any(payment < 0 for payment in repayments) or any(time <= 0 for time in times):
        raise ValueError("repayments must be nonnegative and times must be positive")
    if not any(repayments):
        raise ValueError("at least one repayment must be positive")

    def difference(rate):
        return sum(payment / (1 + rate) ** time for payment, time in zip(repayments, times)) - amount_received

    upper = 1.0
    while difference(upper) > 0:
        upper = 2 * upper + 1
    return brentq(difference, -0.999999, upper)


def rrso(otrzymana_kwota, splaty, czasy):
    """Oblicz RRSO ze spłat obejmujących opłaty i czasów podanych w latach"""
    return annual_percentage_rate(otrzymana_kwota, splaty, czasy)
