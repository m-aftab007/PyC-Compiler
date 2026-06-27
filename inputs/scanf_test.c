#include <stdio.h>

int main() {
    int age;

    printf("Enter your age: ");
    scanf("%d", &age);

    if (age > 16) {
        printf("You are allowed to drive.\n");
    } else {
        printf("You are not allowed to drive.\n");
    }

    return 0;
}
