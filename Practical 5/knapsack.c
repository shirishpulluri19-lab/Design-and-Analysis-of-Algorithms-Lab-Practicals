#include <stdio.h>

int max(int a, int b) {
    return (a > b) ? a : b;
}
int knapsack(int w[], int val[], int n, int W) {
     int dp[n + 1][W + 1];

    for (int i = 0; i <= n; i++) {
        for (int j = 0; j <= W; j++) {
            if (i == 0 || j == 0) {
                dp[i][j] = 0;
            } 
            else if (w[i - 1] <= j) {
                int pick = val[i - 1] + dp[i - 1][j - w[i - 1]];
                int not_pick = dp[i - 1][j];
                dp[i][j] = max(pick, not_pick);
            } 
            else {
                dp[i][j] = dp[i - 1][j];
            }
        }
    }

    return dp[n][W];
}

int main() {
    int n, W;

    printf("Enter number of items: ");
    if (scanf("%d", &n) != 1 || n <= 0) {
        printf("Invalid number of items.\n");
        return 1;
    }

    int val[n], w[n];

    printf("Enter values of %d items:", n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &val[i]);
    }

    printf("Enter weights of %d items:", n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &w[i]);
    }

    printf("Enter knapsack capacity: ");
    if (scanf("%d", &W) != 1 || W < 0) {
        printf("Invalid capacity.\n");
        return 1;
    }

    printf("\nMaximum value in knapsack = %d\n", knapsack(w, val,W,n ));

    return 0;
}