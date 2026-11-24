import numpy as np
from scipy.stats import norm

from .valuation import capm


def portfolio_return(weights, returns):
    """Calculate the weighted portfolio return"""
    return float(np.dot(weights, returns))


def stopa_zwrotu_portfela(udzialy, stopy_zwrotu):
    """Oblicz ważoną stopę zwrotu portfela"""
    return portfolio_return(udzialy, stopy_zwrotu)


def portfolio_variance(weights, covariance):
    """Calculate portfolio variance from weights and a covariance matrix"""
    weights = np.asarray(weights)
    return float(weights @ np.asarray(covariance) @ weights)


def wariancja_portfela(udzialy, macierz_kowariancji):
    """Oblicz wariancję portfela z udziałów i macierzy kowariancji"""
    return portfolio_variance(udzialy, macierz_kowariancji)


def minimum_variance_weights(covariance):
    """Calculate minimum variance portfolio weights allowing short selling"""
    covariance = np.asarray(covariance)
    weights = np.linalg.solve(covariance, np.ones(len(covariance)))
    return weights / weights.sum()


def udzialy_minimalnej_wariancji(macierz_kowariancji):
    """Oblicz udziały portfela minimalnej wariancji z dopuszczoną krótką sprzedażą"""
    return minimum_variance_weights(macierz_kowariancji)


def portfolio_beta(weights, betas):
    """Calculate portfolio beta from asset weights and betas"""
    return float(np.dot(weights, betas))


def beta_portfela(udzialy, bety):
    """Oblicz betę portfela z udziałów i bet składników"""
    return portfolio_beta(udzialy, bety)


def sharpe_ratio(portfolio_return, risk_free_rate, volatility):
    """Calculate the Sharpe ratio"""
    return (portfolio_return - risk_free_rate) / volatility


def wskaznik_sharpea(zwrot_portfela, stopa_wolna_od_ryzyka, odchylenie):
    """Oblicz wskaźnik Sharpe'a"""
    return sharpe_ratio(zwrot_portfela, stopa_wolna_od_ryzyka, odchylenie)


def treynor_ratio(portfolio_return, risk_free_rate, beta):
    """Calculate the Treynor ratio"""
    return (portfolio_return - risk_free_rate) / beta


def wskaznik_treynora(zwrot_portfela, stopa_wolna_od_ryzyka, beta):
    """Oblicz wskaźnik Treynora"""
    return treynor_ratio(zwrot_portfela, stopa_wolna_od_ryzyka, beta)


def jensen_alpha(portfolio_return, risk_free_rate, market_return, beta):
    """Calculate excess return over the CAPM required return"""
    return portfolio_return - capm(risk_free_rate, market_return, beta)


def alfa_jensena(zwrot_portfela, stopa_wolna_od_ryzyka, zwrot_rynku, beta):
    """Oblicz nadwyżkę zwrotu ponad stopę wymaganą z CAPM"""
    return jensen_alpha(zwrot_portfela, stopa_wolna_od_ryzyka, zwrot_rynku, beta)


def normal_value_at_risk(value, daily_volatility, confidence=0.95, days=1):
    """Calculate normal VaR assuming zero mean return and independent daily returns"""
    if not 0.5 < confidence < 1 or days <= 0 or daily_volatility < 0 or value < 0:
        raise ValueError("provide confidence between 0.5 and 1, positive days and nonnegative value and volatility")
    return float(value * norm.ppf(confidence) * daily_volatility * np.sqrt(days))


def wartosc_zagrozona(wartosc, dzienne_odchylenie, ufnosc=0.95, dni=1):
    """Oblicz normalny VaR przy zerowej średniej i niezależnych zwrotach dziennych"""
    return normal_value_at_risk(wartosc, dzienne_odchylenie, ufnosc, dni)


def futures_hedge_contracts(value, beta, futures_price, multiplier):
    """Calculate the number of futures contracts to sell for a beta hedge before rounding"""
    return beta * value / (multiplier * futures_price)


def liczba_kontraktow_zabezpieczajacych(wartosc, beta, cena_futures, mnoznik):
    """Oblicz liczbę kontraktów do sprzedaży dla zabezpieczenia bety przed zaokrągleniem"""
    return futures_hedge_contracts(wartosc, beta, cena_futures, mnoznik)
