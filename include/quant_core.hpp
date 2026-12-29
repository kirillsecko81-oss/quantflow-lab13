#pragma once

#include <cstddef>
#include <vector>

namespace quant {

// Простое скользящее среднее за последние n точек.
double sma(const std::vector<double>& prices, std::size_t n);

// Экспоненциальное скользящее среднее; возвращает столько же точек, сколько на входе.
std::vector<double> ema(const std::vector<double>& prices, std::size_t n);

// Максимальная просадка ряда как доля от максимума, в диапазоне [0, 1].
double max_drawdown(const std::vector<double>& prices);

}  // namespace quant
