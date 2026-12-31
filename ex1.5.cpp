#include <iostream>

int main() {
    std::cout << "Enter three numbers:" << std::endl;
    int v1 = 0, v2 = 0, v3 = 0;
    std::cin >> v1 >> v2 >> v3;
    std::cout << "The product of " << v1;
    std::cout << " and " << v2;
    std::cout << " and " << v3;
    std::cout << " is " << v1 * v2 * v3;
    std::cout << std::endl;
    return 0;
}
