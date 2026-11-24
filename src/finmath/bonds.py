from .basic import present_value_annuity_immediate, pv
from .loans import annual_percentage_rate


def bond_price(face_value, coupon_rate, rate, periods):
    """Calculate the bond price using coupon and discount rates per payment period"""
    return present_value_annuity_immediate(face_value * coupon_rate, rate, periods) + pv(face_value, rate, periods)


def cena_obligacji(nominal, stopa_kuponowa, stopa, liczba_okresow):
    """Oblicz cenę obligacji przy stopach za okres kuponowy"""
    return bond_price(nominal, stopa_kuponowa, stopa, liczba_okresow)


def current_yield(coupon, price):
    """Calculate the current yield from the annual coupon and market price"""
    return coupon / price


def biezaca_stopa_zwrotu(kupon, cena):
    """Oblicz bieżącą stopę zwrotu z rocznego kuponu i ceny rynkowej"""
    return current_yield(kupon, cena)


def yield_to_maturity(price, face_value, coupon_rate, years):
    """Calculate the yield to maturity of a bond with annual coupons"""
    if not isinstance(years, int) or isinstance(years, bool) or years <= 0:
        raise ValueError("years must be a positive integer")
    payments = [face_value * coupon_rate] * years
    payments[-1] += face_value
    return annual_percentage_rate(price, payments, range(1, years + 1))


def rentownosc_do_wykupu(cena, nominal, stopa_kuponowa, lata):
    """Oblicz rentowność do wykupu obligacji z rocznymi kuponami"""
    return yield_to_maturity(cena, nominal, stopa_kuponowa, lata)


def accrued_interest(coupon, days_elapsed, days_in_period):
    """Calculate accrued interest from the coupon for the current payment period"""
    return coupon * days_elapsed / days_in_period


def narosle_odsetki(kupon, dni_od_kuponu, dni_w_okresie):
    """Oblicz narosłe odsetki z kuponu za bieżący okres"""
    return accrued_interest(kupon, dni_od_kuponu, dni_w_okresie)


def macaulay_duration(face_value, coupon_rate, rate, years):
    """Calculate Macaulay duration in years for a bond with annual coupons"""
    coupon = face_value * coupon_rate
    weighted = sum(year * coupon / (1 + rate) ** year for year in range(1, years + 1))
    weighted += years * pv(face_value, rate, years)
    return weighted / bond_price(face_value, coupon_rate, rate, years)


def czas_trwania_macaulaya(nominal, stopa_kuponowa, stopa, lata):
    """Oblicz czas trwania Macaulaya w latach dla rocznych kuponów"""
    return macaulay_duration(nominal, stopa_kuponowa, stopa, lata)


def modified_duration(duration, rate, payments_per_year=1):
    """Calculate modified duration from Macaulay duration and the nominal annual yield"""
    return duration / (1 + rate / payments_per_year)


def zmodyfikowany_czas_trwania(czas_trwania, stopa, platnosci_na_rok=1):
    """Oblicz zmodyfikowany czas trwania z nominalnej rentowności rocznej"""
    return modified_duration(czas_trwania, stopa, platnosci_na_rok)


def bond_convexity(face_value, coupon_rate, rate, years):
    """Calculate convexity for a bond with annual coupons"""
    coupon = face_value * coupon_rate
    weighted = sum(year * (year + 1) * coupon / (1 + rate) ** (year + 2) for year in range(1, years + 1))
    weighted += years * (years + 1) * face_value / (1 + rate) ** (years + 2)
    return weighted / bond_price(face_value, coupon_rate, rate, years)


def wypuklosc_obligacji(nominal, stopa_kuponowa, stopa, lata):
    """Oblicz wypukłość obligacji z rocznymi kuponami"""
    return bond_convexity(nominal, stopa_kuponowa, stopa, lata)
