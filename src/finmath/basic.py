import math


def avgreturn(returns):
    """Calculate the annualized return from annual returns"""
    return math.prod(returns) ** (1 / len(returns))


def sredni_zwrot(zwroty):
    """Oblicz średnią geometryczną rocznych współczynników zwrotu."""
    return avgreturn(zwroty)


def intrest(periods, rate, cap_per_period=1):
    """Calculate the interest earned over a number of periods given a rate and capital per period,
    assuming cap_per_period discrete capitalizations per period (given as a fraction of initial capital)"""
    return (1 + rate / cap_per_period) ** (periods * cap_per_period) - 1


def oprocentowanie(liczba_okresow, stopa, kapitalizacje_na_okres=1):
    """Oblicz odsetki jako część kapitału początkowego przy kapitalizacji dyskretnej."""
    return intrest(liczba_okresow, stopa, kapitalizacje_na_okres)


def continous_interest(periods, rate):
    """Calculate the interest earned over a number of periods given a rate and capital per period,
    assuming continous capitalization (given as a fraction of initial capital)"""
    return math.exp(rate * periods) - 1


def oprocentowanie_ciagle(liczba_okresow, stopa):
    """Oblicz odsetki jako część kapitału początkowego przy kapitalizacji ciągłej."""
    return continous_interest(liczba_okresow, stopa)


def esrp(nominal, capitalizations_per_year):
    """Calculate the effective annual rate from a nominal rate and number of capitalizations per year"""
    return (1 + nominal / capitalizations_per_year) ** capitalizations_per_year - 1


def efektywna_stopa_roczna(stopa_nominalna, kapitalizacje_na_rok):
    """Oblicz efektywną roczną stopę procentową."""
    return esrp(stopa_nominalna, kapitalizacje_na_rok)


def pv(fv, rate, years):
    """Calculate the present value of a future value given a rate and number of years"""
    return fv / ((1 + rate) ** years)


def wartosc_obecna(wartosc_przyszla, stopa, lata):
    """Oblicz wartość obecną przyszłej kwoty."""
    return pv(wartosc_przyszla, stopa, lata)


def fv(pv, rate, years):
    """Calculate the future value of a present value given a rate and number of years"""
    return pv * (1 + rate) ** years


def wartosc_przyszla(wartosc_obecna, stopa, lata):
    """Oblicz wartość przyszłą obecnej kwoty."""
    return fv(wartosc_obecna, stopa, lata)


def future_value_annuity_immediate(payment, rate, periods):
    """Calculate the future value of an annuity paid at the end of each period"""
    if rate == 0:
        return payment * periods
    return payment * ((1 + rate) ** periods - 1) / rate


def wartosc_przyszla_renty_z_dolu(rata, stopa, liczba_okresow):
    """Wartość przyszła równych rat płatnych na koniec każdego okresu."""
    return future_value_annuity_immediate(rata, stopa, liczba_okresow)


def future_value_annuity_due(payment, rate, periods):
    """Calculate the future value of an annuity paid at the beginning of each period"""
    return future_value_annuity_immediate(payment, rate, periods) * (1 + rate)


def wartosc_przyszla_renty_z_gory(rata, stopa, liczba_okresow):
    """Wartość przyszła równych rat płatnych na początku każdego okresu."""
    return future_value_annuity_due(rata, stopa, liczba_okresow)


def present_value_perpetuity(payment, rate, due=False):
    """Calculate the present value of a perpetuity paid at the end or beginning of each period"""
    return payment / rate * (1 + rate if due else 1)


def wartosc_obecna_renty_wieczystej(rata, stopa, z_gory=False):
    """Oblicz wartość obecną renty wieczystej płatnej z dołu lub z góry"""
    return present_value_perpetuity(rata, stopa, z_gory)
