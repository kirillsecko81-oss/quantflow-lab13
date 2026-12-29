#!/usr/bin/env bash
# Локальное выполнение матрицы сборки в контейнере: 2 компилятора x 2 режима.
#
#   bash matrix.sh [образ]
#
# Образ должен содержать cmake, make, g++ и clang++. По умолчанию используется
# quantflow-ci:local (собирается командой docker build -f docker/Dockerfile.ci).
set -u

IMAGE="${1:-quantflow-ci:local}"
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "image:   ${IMAGE}"
echo "project: ${PROJECT_DIR}"
echo
printf '%-8s %-8s %-8s %-8s %s\n' "compiler" "mode" "result" "seconds" "tests"
printf '%-8s %-8s %-8s %-8s %s\n' "--------" "------" "------" "-------" "-----"

failed=0
for compiler in gcc clang; do
  case "${compiler}" in
    gcc) cxx=g++ ;;
    clang) cxx=clang++ ;;
  esac
  for mode in Debug Release; do
    workdir="/tmp/cell-${compiler}-${mode}"
    start=$(date +%s)
    output=$(docker run --rm -v "${PROJECT_DIR}:/src:ro" -w /src "${IMAGE}" bash -lc "
      set -e
      rm -rf ${workdir} && cp -r /src ${workdir} && cd ${workdir}
      cmake -S . -B build -DCMAKE_BUILD_TYPE=${mode} -DCMAKE_CXX_COMPILER=${cxx} > /dev/null
      cmake --build build -j\"\$(nproc)\" > /dev/null
      cd build && ctest --output-on-failure > /dev/null
    " 2>&1)
    status=$?
    seconds=$(( $(date +%s) - start ))
    if [ ${status} -eq 0 ]; then
      printf '%-8s %-8s %-8s %-8s %s\n' "${compiler}" "${mode}" "ok" "${seconds}" "passed"
    else
      printf '%-8s %-8s %-8s %-8s %s\n' "${compiler}" "${mode}" "FAILED" "${seconds}" "see log"
      printf '%s\n' "${output}" | tail -n 15
      failed=$((failed + 1))
    fi
  done
done

echo
if [ ${failed} -eq 0 ]; then
  echo "matrix: all four cells passed"
else
  echo "matrix: ${failed} cell(s) failed"
  exit 1
fi
