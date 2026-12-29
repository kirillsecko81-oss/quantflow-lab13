#include "quant_core.hpp"

#include <cmath>
#include <cstdio>
#include <stdexcept>
#include <vector>

namespace {

int failures = 0;

void check(bool condition, const char* name) {
  if (!condition) {
    std::fprintf(stderr, "FAIL: %s\n", name);
    ++failures;
  }
}

bool close(double a, double b, double eps = 1e-9) { return std::fabs(a - b) < eps; }

template <typename Callable>
void check_throws(Callable call, const char* name) {
  try {
    call();
  } catch (const std::invalid_argument&) {
    return;
  }
  std::fprintf(stderr, "FAIL: %s (no exception)\n", name);
  ++failures;
}

}  // namespace

int main() {
  const std::vector<double> up{1, 2, 3, 4, 5};
  check(close(quant::sma(up, 3), 4.0), "sma last three");
  check(close(quant::sma(up, 1), 5.0), "sma window one");
  check(close(quant::max_drawdown(up), 0.0), "drawdown of rising series");

  const std::vector<double> down{10, 5, 20, 10};
  check(close(quant::max_drawdown(down), 0.5), "drawdown of falling series");

  const std::vector<double> ema_series = quant::ema(up, 3);
  check(ema_series.size() == up.size(), "ema size matches input");
  check(close(ema_series[2], quant::sma(up, 3)), "ema seed equals sma");
  check(ema_series.back() > ema_series.front(), "ema follows rising series");

  check_throws([&up] { quant::sma(up, 0); }, "sma rejects zero window");
  check_throws([&up] { quant::sma(up, 99); }, "sma rejects short series");
  check_throws([] { quant::max_drawdown({}); }, "drawdown rejects empty series");

  if (failures == 0) std::printf("all tests passed\n");
  return failures == 0 ? 0 : 1;
}
