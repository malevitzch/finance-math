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
