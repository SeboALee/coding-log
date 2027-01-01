#include <iostream>

int main() {
    for (int i = 10; i >= 0; --i)
        std::cout << i << std::endl;
    int sum = 0;
    for (int i = 50; i <= 100; ++i)
        sum += i;
    std::cout << "The sum of all numbers 50 through 100 is " << sum << std::endl;
    return 0;
}
