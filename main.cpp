#include <fmt/format.h>
#include <spdlog/spdlog.h>

int main() {
    spdlog::info("Hello from spdlog!");
    fmt::print("Hello from fmt! The answer is {}\n", 42);
    return 0;
}
