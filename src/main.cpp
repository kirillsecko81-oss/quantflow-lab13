#include "quant_core.hpp"

#include <cstdio>
#include <cstdlib>
#include <exception>
#include <stdexcept>
#include <string>
#include <vector>

namespace {

std::vector<double> parse(int argc, char** argv) {
  std::vector<double> prices;
  for (int i = 1; i < argc; ++i) {
    const std::string arg(argv[i]);
    std::size_t used = 0;
    const double value = std::stod(arg, &used);
    if (used != arg.size()) throw std::invalid_argument("bad number: " + arg);
    prices.push_back(value);
  }
  return prices;
}

}  // namespace

int main(int argc, char** argv) {
  try {
    const std::vector<double> prices = parse(argc, argv);
    const std::size_t window = prices.size() < 3 ? prices.size() : 3;
    std::printf(
        "{\"count\": %zu, \"sma\": %.6f, \"ema\": %.6f, \"max_drawdown\": %.6f}\n",
        prices.size(), quant::sma(prices, window), quant::ema(prices, window).back(),
        quant::max_drawdown(prices));
    return 0;
  } catch (const std::exception& error) {
    std::fprintf(stderr, "quant-cli: %s\n", error.what());
    return 2;
  }
}
