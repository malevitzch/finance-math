import math


def futures_profit(opening_price, closing_price, multiplier=1, contracts=1):
    """Calculate futures profit using a negative number of contracts for a short position"""
    return (closing_price - opening_price) * multiplier * contracts


def wynik_kontraktu(cena_otwarcia, cena_zamkniecia, mnoznik=1, liczba_kontraktow=1):
    """Oblicz wynik kontraktu używając ujemnej liczby dla pozycji krótkiej"""
    return futures_profit(cena_otwarcia, cena_zamkniecia, mnoznik, liczba_kontraktow)


def forward_price(spot, rate, years, costs=0, benefits=0):
    """Calculate the forward price with simple interest and costs and benefits at maturity"""
    return spot * (1 + rate * years) + costs - benefits


def cena_terminowa(cena_kasowa, stopa, lata, koszty=0, korzysci=0):
    """Oblicz cenę terminową przy oprocentowaniu prostym"""
    return forward_price(cena_kasowa, stopa, lata, koszty, korzysci)


def futures_basis(spot, futures):
    """Calculate the futures basis"""
    return spot - futures


def baza_kontraktu(cena_kasowa, cena_kontraktu):
    """Oblicz bazę kontraktu terminowego"""
    return futures_basis(cena_kasowa, cena_kontraktu)


def fx_forward_price(spot, domestic_rate, foreign_rate, years):
    """Calculate the FX forward price using simple interest rates"""
    return spot * (1 + domestic_rate * years) / (1 + foreign_rate * years)


def kurs_terminowy_waluty(kurs_kasowy, stopa_krajowa, stopa_zagraniczna, lata):
    """Oblicz kurs terminowy waluty przy oprocentowaniu prostym"""
    return fx_forward_price(kurs_kasowy, stopa_krajowa, stopa_zagraniczna, lata)


def option_payoff(spot, strike, option_type="call"):
    """Calculate the option payoff at expiry"""
    if option_type == "call":
        return max(spot - strike, 0)
    if option_type == "put":
        return max(strike - spot, 0)
    raise ValueError("option_type must be call or put")


def wyplata_opcji(cena, cena_wykonania, rodzaj="call"):
    """Oblicz wypłatę opcji w dniu wygaśnięcia"""
    return option_payoff(cena, cena_wykonania, rodzaj)


def option_profit(spot, strike, premium, option_type="call", contracts=1, multiplier=1):
    """Calculate option profit using negative contracts for a short position"""
    return (option_payoff(spot, strike, option_type) - premium) * contracts * multiplier


def wynik_opcji(cena, cena_wykonania, premia, rodzaj="call", liczba_kontraktow=1, mnoznik=1):
    """Oblicz wynik opcji używając ujemnej liczby dla pozycji krótkiej"""
    return option_profit(cena, cena_wykonania, premia, rodzaj, liczba_kontraktow, mnoznik)


def option_time_value(premium, spot, strike, option_type="call"):
    """Calculate the option time value from its premium and intrinsic value"""
    return premium - option_payoff(spot, strike, option_type)


def wartosc_czasowa_opcji(premia, cena, cena_wykonania, rodzaj="call"):
    """Oblicz wartość czasową opcji"""
    return option_time_value(premia, cena, cena_wykonania, rodzaj)


def european_option_lower_bound(spot, strike, rate, years, dividend_yield=0, option_type="call"):
    """Calculate the lower bound for a European option with continuous dividend yield"""
    stock = spot * math.exp(-dividend_yield * years)
    exercise = strike * math.exp(-rate * years)
    if option_type == "call":
        return max(stock - exercise, 0)
    if option_type == "put":
        return max(exercise - stock, 0)
    raise ValueError("option_type must be call or put")


def dolna_granica_opcji_europejskiej(cena, cena_wykonania, stopa, lata, stopa_dywidendy=0, rodzaj="call"):
    """Oblicz dolną granicę ceny opcji europejskiej"""
    return european_option_lower_bound(cena, cena_wykonania, stopa, lata, stopa_dywidendy, rodzaj)


def binomial_option_price(spot, strike, rate, volatility, years, steps, option_type="call", american=False):
    """Price an option using a CRR tree without dividends"""
    if not isinstance(steps, int) or isinstance(steps, bool) or steps <= 0 or years <= 0 or volatility <= 0:
        raise ValueError("steps, years and volatility must be positive")
    dt = years / steps
    up = math.exp(volatility * math.sqrt(dt))
    down = 1 / up
    probability = (math.exp(rate * dt) - down) / (up - down)
    if not 0 <= probability <= 1:
        raise ValueError("risk-neutral probability is outside [0, 1]")
    values = [option_payoff(spot * up ** j * down ** (steps - j), strike, option_type) for j in range(steps + 1)]
    discount = math.exp(-rate * dt)
    for i in range(steps - 1, -1, -1):
        values = [discount * (probability * values[j + 1] + (1 - probability) * values[j]) for j in range(i + 1)]
        if american:
            values = [max(value, option_payoff(spot * up ** j * down ** (i - j), strike, option_type)) for j, value in enumerate(values)]
    return values[0]


def cena_opcji_dwumianowa(cena, cena_wykonania, stopa, zmiennosc, lata, kroki, rodzaj="call", amerykanska=False):
    """Oblicz cenę opcji modelem CRR bez dywidend"""
    return binomial_option_price(cena, cena_wykonania, stopa, zmiennosc, lata, kroki, rodzaj, amerykanska)
