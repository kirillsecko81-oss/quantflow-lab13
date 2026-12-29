# quantflow — проект для лабораторной № 13

Учебная реконструкция опорного проекта `quantflow` для занятия 13
«Непрерывная интеграция и доставка». Исходный архив курса не прилагался к заданию,
поэтому проект собран заново с той же структурой, что описана в PDF.

## Состав

| Путь | Назначение |
|---|---|
| `CMakeLists.txt`, `include/`, `src/`, `tests/` | C++-ядро `quant_core` и CLI `quant-cli` |
| `matrix.sh` | матрица сборки: 2 компилятора × 2 режима, в контейнере |
| `bugdemo.cpp` | одна ошибка в четырёх режимах сборки (задание 2) |
| `docker/Dockerfile.ci` | образ с g++, clang++, cmake для матрицы |
| `scripts/check_source_format.sh` | шаг варианта ALFA: проверка формата исходных текстов |
| `services/risk-model/` | модель и контроль качества `eval_model.py` (задание 5) |
| `services/indicators-api/` | HTTP-сервис индикаторов и его образ (дымовой тест) |
| `.github/workflows/ci.yml` | рабочий процесс конвейера |
| `docs/` | измерения, журнал решений, схема конвейера |

## Вариант

Вариант 1 (ALFA): порог качества 4 %, тег образа `sha`, предел размера образа
160 МБ, дополнительный шаг — проверка формата исходных текстов.

## Локальный запуск

```bash
docker build -f docker/Dockerfile.ci -t quantflow-ci:local .
bash matrix.sh quantflow-ci:local
```

```bash
cd services/risk-model && python3 eval_model.py --min-improvement 0.04
```
