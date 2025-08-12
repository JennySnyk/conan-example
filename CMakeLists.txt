cmake_minimum_required(VERSION 3.15)
project(ConanSBOMExample)

set(CMAKE_CXX_STANDARD 17)

find_package(fmt REQUIRED)
find_package(spdlog REQUIRED)

add_executable(example main.cpp)
target_link_libraries(example fmt::fmt spdlog::spdlog)
