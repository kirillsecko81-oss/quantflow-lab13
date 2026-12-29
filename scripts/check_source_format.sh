#!/usr/bin/env bash
# Вариант ALFA: проверка формата исходных текстов.
#
# Условие прохождения — каждый исходный файл проекта:
#   * в кодировке UTF-8;
#   * с переводами строк LF, без символов CR;
#   * без символов табуляции;
#   * со строками не длиннее 120 символов (считаются символы, не байты);
#   * заканчивается переводом строки.
set -u

# Чтобы ${#line} считал символы, а не байты, нужна многобайтовая локаль.
export LC_ALL="${LC_ALL:-C.UTF-8}"

MAX_LENGTH=120
ROOT="${1:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"

mapfile -t files < <(
  find "${ROOT}" -type f \
    \( -name '*.c' -o -name '*.cpp' -o -name '*.h' -o -name '*.hpp' \
       -o -name '*.py' -o -name '*.sh' -o -name '*.yml' -o -name '*.yaml' \) \
    -not -path '*/.git/*' -not -path '*/build/*' -not -path '*/__pycache__/*' | sort
)

violations=0
report() {
  printf 'НАРУШЕНИЕ %s:%s — %s\n' "$1" "$2" "$3"
  violations=$((violations + 1))
}

for file in "${files[@]}"; do
  relative="${file#"${ROOT}"/}"

  if grep -q $'\r' "${file}"; then
    report "${relative}" "-" "найден символ CR (ожидается LF)"
  fi

  if grep -q $'\t' "${file}"; then
    report "${relative}" "-" "найдена табуляция"
  fi

  if [ -s "${file}" ] && [ -n "$(tail -c 1 "${file}")" ]; then
    report "${relative}" "-" "нет перевода строки в конце файла"
  fi

  if ! iconv -f UTF-8 -t UTF-8 "${file}" > /dev/null 2>&1; then
    report "${relative}" "-" "файл не является корректным UTF-8"
  fi

  number=0
  while IFS= read -r line || [ -n "${line}" ]; do
    number=$((number + 1))
    if [ "${#line}" -gt "${MAX_LENGTH}" ]; then
      report "${relative}" "${number}" \
        "строка длиннее ${MAX_LENGTH} символов (${#line})"
    fi
  done < "${file}"
done

echo "проверено файлов: ${#files[@]}"
if [ "${violations}" -eq 0 ]; then
  echo "РЕЗУЛЬТАТ: формат исходных текстов соблюдён"
  exit 0
fi

echo "РЕЗУЛЬТАТ: найдено нарушений формата: ${violations}"
exit 1
