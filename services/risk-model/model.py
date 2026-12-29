"""Модель прогноза ряда: экспоненциальное сглаживание с затуханием.

Коэффициент затухания DAMPING определяет, насколько модель доверяет
последнему наблюдению:
  * небольшое значение (0.2) — сильное сглаживание шума;
  * значение около единицы (0.98) — прогноз почти равен последней цене,
    то есть модель вырождается в базовое правило.
"""

DAMPING = 0.2


def forecast_series(prices, damping=DAMPING):
    """Одношаговые прогнозы: forecast[i] — прогноз prices[i] по данным до i."""
    if not prices:
        raise ValueError("forecast_series: empty series")
    forecasts = []
    level = prices[0]
    for price in prices:
        forecasts.append(level)
        level += damping * (price - level)
    return forecasts
