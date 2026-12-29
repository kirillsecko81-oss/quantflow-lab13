cmake_minimum_required(VERSION 3.20)
project(quantflow LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

add_library(quant_core src/quant_core.cpp)
target_include_directories(quant_core PUBLIC include)

add_executable(quant-cli src/main.cpp)
target_link_libraries(quant-cli PRIVATE quant_core)

enable_testing()

add_executable(test_quant_core tests/test_quant_core.cpp)
target_link_libraries(test_quant_core PRIVATE quant_core)
add_test(NAME quant_core COMMAND test_quant_core)
