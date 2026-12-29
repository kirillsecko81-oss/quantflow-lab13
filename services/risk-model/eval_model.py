"""Контроль качества модели: сравнение с базовым уровнем.

Базовый уровень — намеренно простое правило «завтра будет как сегодня»
(persistence). Модель признаётся пригодной, только если она превосходит
базовый уровень не меньше чем на заданный порог.
"""

import argparse
import csv
import sys

from model import DAMPING, forecast_series


def load_prices(path):
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None or "close" not in reader.fieldnames:
            raise SystemExit(f"{path}: ожидается столбец 'close'")
        return [float(row["close"]) for row in reader]


def rmse(expected, actual):
    if not expected or len(expected) != len(actual):
        raise ValueError("rmse: series must be non-empty and equal length")
    total = sum((e - a) ** 2 for e, a in zip(expected, actual))
    return (total / len(expected)) ** 0.5


def main():
    parser = argparse.ArgumentParser(description="Контроль качества модели")
    parser.add_argument("--data", default="data.csv", help="файл с рядом")
    parser.add_argument(
        "--min-improvement",
        type=float,
        default=0.04,
        help="минимальное улучшение над базовым уровнем, доля (по умолчанию 0.04)",
    )
    parser.add_argument(
        "--damping",
        type=float,
        default=DAMPING,
        help=f"коэффициент затухания (по умолчанию {DAMPING})",
    )
    args = parser.parse_args()

    prices = load_prices(args.data)
    if len(prices) < 3:
        raise SystemExit("рядов короче трёх точек недостаточно")

    actual = prices[1:]

    # Базовый уровень: прогноз на шаг вперёд равен предыдущему значению.
    baseline_forecasts = prices[:-1]

    # Модель: сглаживание; прогноз точки i строится по данным до неё.
    model_forecasts = forecast_series(prices, damping=args.damping)[:-1]

    baseline_score = rmse(baseline_forecasts, actual)
    model_score = rmse(model_forecasts, actual)
    improvement = (baseline_score - model_score) / baseline_score

    print(f"точек в ряду          : {len(prices)}")
    print(f"коэффициент затухания : {args.damping}")
    print(f"RMSE базового уровня  : {baseline_score:.6f}")
    print(f"RMSE модели           : {model_score:.6f}")
    print(f"улучшение             : {improvement:.2%}")
    print(f"порог                 : {args.min_improvement:.2%}")

    if improvement >= args.min_improvement:
        print("РЕЗУЛЬТАТ: контроль качества пройден")
        return 0

    print(
        f"РЕЗУЛЬТАТ: контроль качества НЕ пройден — "
        f"{improvement:.2%} меньше порога {args.min_improvement:.2%}"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
