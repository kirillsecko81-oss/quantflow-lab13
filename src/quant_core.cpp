#include "quant_core.hpp"

#include <algorithm>
#include <numeric>
#include <stdexcept>

namespace quant {

double sma(const std::vector<double>& prices, std::size_t n) {
  if (n == 0) throw std::invalid_argument("sma: n must be positive");
  if (prices.size() < n) throw std::invalid_argument("sma: not enough prices");
  const auto begin = prices.end() - static_cast<std::ptrdiff_t>(n);
  const double sum = std::accumulate(begin, prices.end(), 0.0);
  return sum / static_cast<double>(n);
}

std::vector<double> ema(const std::vector<double>& prices, std::size_t n) {
  if (n == 0) throw std::invalid_argument("ema: n must be positive");
  if (prices.size() < n) throw std::invalid_argument("ema: not enough prices");
  const double alpha = 2.0 / (static_cast<double>(n) + 1.0);
  std::vector<double> out;
  out.reserve(prices.size());
  double prev = sma(prices, n);
  for (std::size_t i = 0; i < prices.size(); ++i) {
    if (i < n) {
      out.push_back(prev);
      continue;
    }
    prev = alpha * prices[i] + (1.0 - alpha) * prev;
    out.push_back(prev);
  }
  return out;
}

double max_drawdown(const std::vector<double>& prices) {
  if (prices.empty()) throw std::invalid_argument("max_drawdown: empty prices");
  double peak = prices.front();
  double worst = 0.0;
  for (const double price : prices) {
    peak = std::max(peak, price);
    if (peak > 0.0) {
      const double drop = (peak - price) / peak;
      worst = std::max(worst, drop);
    }
  }
  return worst;
}

}  // namespace quant
