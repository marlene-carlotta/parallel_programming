#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>

bool hadamard_col_major(size_t n, const double a[n][n], const double b[n][n], double c[n][n]) {

    for (size_t j = 0; j < n; ++j) {
        for (size_t i = 0; i < n; ++i) {
            c[i][j] = a[i][j] * b[i][j];
        }
    }

    return true;
}

void print_matrix(size_t n, const double m[n][n]) {
    for (size_t i = 0; i < n; ++i) {
        for (size_t j = 0; j < n; ++j) {
            printf("%.1f\t", m[i][j]);
        }
        printf("\n");
    }
}

int main(int argc, char** argv) {

	if (argc < 2) {
        printf("Format: %s <Dimension N>\n", argv[0]);
        return 1;
    }

    size_t n = atoi(argv[1]);

    double (*a)[n] = malloc(sizeof(double[n][n]));
    double (*b)[n] = malloc(sizeof(double[n][n]));
    double (*c)[n] = malloc(sizeof(double[n][n]));


    // fill matrices with random values 1-9
    for (size_t i = 0; i < n; ++i) {
        for (size_t j = 0; j < n; ++j) {
            a[i][j] = ((i + j) % 9) + 1.0;
            b[i][j] = ((i + j) % 9) + 1.0;
        }
    }

    // call hadamard
    printf("--- Version 1: Col-Major (Dimension: %zux%zu) ---\n", n, n);
    if (hadamard_col_major(n, a, b, c)) {
        if (n <= 10) {
            print_matrix(n, c);
        } else {
            printf("Matrix completely computed.\n");
        }
    }

	free(a);
    free(b);
    free(c);

    return 0;
}