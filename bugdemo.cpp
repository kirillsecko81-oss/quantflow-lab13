// Демонстрация одной и той же ошибки в разных режимах сборки.
//
// Ошибка: чтение за границей std::vector через operator[] — неопределённое
// поведение. Разные режимы сборки обращаются с ней по-разному, и только часть
// из них позволяет обнаружить проблему.
#include <cstdio>
#include <vector>

int main() {
  const std::vector<int> values{1, 2, 3};
  const int index = 5;                 // заведомо за пределами size() == 3
  const int witness = values[index];   // неопределённое поведение
  std::printf("size=%zu index=%d value=%d\n", values.size(), index, witness);
  return 0;
}
