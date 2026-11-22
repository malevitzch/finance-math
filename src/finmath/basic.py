import math


def avgreturn(returns):
    """Calculate the annualized return from annual returns"""
    return math.prod(returns) ** (1 / len(returns))


def intrest(periods, rate, cap_per_period=1):
    """Calculate the interest earned over a number of periods given a rate and capital per period,
    assuming cap_per_period discrete capitalizations per period (given as a fraction of initial capital)"""
    return (1 + rate / cap_per_period) ** (periods * cap_per_period) - 1


def continous_interest(periods, rate):
    """Calculate the interest earned over a number of periods given a rate and capital per period,
    assuming continous capitalization (given as a fraction of initial capital)"""
    return math.exp(rate * periods) - 1


def esrp(nominal, capitalizations_per_year):
    """Calculate the effective annual rate from a nominal rate and number of capitalizations per year"""
    return (1 + nominal / capitalizations_per_year) ** capitalizations_per_year - 1


def pv(fv, rate, years):
    """Calculate the present value of a future value given a rate and number of years"""
    return fv / ((1 + rate) ** years)


def fv(pv, rate, years):
    """Calculate the future value of a present value given a rate and number of years"""
    return pv * (1 + rate) ** years
