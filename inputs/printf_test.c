int main() {
    int marks;
    int bonus;
    int sum;
    int pass;

    marks = 75;
    bonus = 5;
    sum = marks + bonus;

    if (sum > 50) {
        pass = 1;
    } else {
        pass = 0;
    }

    printf("Sum = %d\n", sum);
    printf("Pass = %d\n", pass);

    return 0;
}
