from .basic import net_present_value, present_value_growing_perpetuity


def capm(risk_free_rate, market_return, beta):
    """Calculate the required return using CAPM"""
    return risk_free_rate + beta * (market_return - risk_free_rate)


def wymagana_stopa_zwrotu(stopa_wolna_od_ryzyka, zwrot_rynku, beta):
    """Oblicz wymaganą stopę zwrotu z modelu CAPM"""
    return capm(stopa_wolna_od_ryzyka, zwrot_rynku, beta)


def gordon_price(next_dividend, equity_cost, growth):
    """Calculate the stock price from the next dividend using the Gordon model"""
    return present_value_growing_perpetuity(next_dividend, equity_cost, growth)


def cena_gordona(przyszla_dywidenda, koszt_kapitalu, wzrost):
    """Oblicz cenę akcji z przyszłej dywidendy w modelu Gordona"""
    return gordon_price(przyszla_dywidenda, koszt_kapitalu, wzrost)


def wacc(equity, debt, equity_cost, debt_cost, tax_rate):
    """Calculate the weighted average cost of capital including the tax shield"""
    return (equity * equity_cost + debt * debt_cost * (1 - tax_rate)) / (equity + debt)


def sredni_wazony_koszt_kapitalu(kapital_wlasny, dlug, koszt_kapitalu, koszt_dlugu, podatek):
    """Oblicz średni ważony koszt kapitału z tarczą podatkową"""
    return wacc(kapital_wlasny, dlug, koszt_kapitalu, koszt_dlugu, podatek)


def levered_beta(unlevered_beta, debt, equity, tax_rate):
    """Calculate beta with debt using the Hamada equation"""
    return unlevered_beta * (1 + (1 - tax_rate) * debt / equity)


def beta_z_dlugiem(beta_bez_dlugu, dlug, kapital_wlasny, podatek):
    """Oblicz betę z długiem z równania Hamady"""
    return levered_beta(beta_bez_dlugu, dlug, kapital_wlasny, podatek)


def free_cash_flow_to_firm(ebit, tax_rate, depreciation, capex, working_capital_change):
    """Calculate free cash flow to the firm"""
    return ebit * (1 - tax_rate) + depreciation - capex - working_capital_change


def wolne_przeplywy_dla_firmy(ebit, podatek, amortyzacja, inwestycje, zmiana_kapitalu_obrotowego):
    """Oblicz wolne przepływy pieniężne dla firmy"""
    return free_cash_flow_to_firm(ebit, podatek, amortyzacja, inwestycje, zmiana_kapitalu_obrotowego)


def discounted_cash_flow(cash_flows, rate, growth):
    """Calculate value from annual cash flows starting in year one and terminal growth"""
    cash_flows = list(cash_flows)
    if not cash_flows:
        raise ValueError("provide at least one cash flow")
    terminal_value = present_value_growing_perpetuity(cash_flows[-1] * (1 + growth), rate, growth)
    return net_present_value([0] + cash_flows, rate) + terminal_value / (1 + rate) ** len(cash_flows)


def wycena_dcf(przeplywy, stopa, wzrost):
    """Oblicz wartość z rocznych przepływów od pierwszego roku i wzrostu rezydualnego"""
    return discounted_cash_flow(przeplywy, stopa, wzrost)
