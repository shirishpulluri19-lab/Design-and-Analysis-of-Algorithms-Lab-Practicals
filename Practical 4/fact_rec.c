#include <stdio.h>

int r_f(int n) {
    if (n == 0||n==1)
        return 1;
    else
        return n * r_f(n - 1);
}

int main() {
    int num;
    
    printf("Enter a number: ");
    scanf("%d", &num);
    
    printf("Factorial of %d is = %d\n", num, i_f(num));
    return 0;
}