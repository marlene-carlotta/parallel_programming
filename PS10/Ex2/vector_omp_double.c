#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
#include <omp.h>

int verification(double *a, int size) {
    int limit = (size / 10) * 10;

    //checking if the last pattern is correct
    double expected_pattern[10] = {
        0.0, 1000000.0, 4000000.0, 9000000.0, 16000000.0,
        0.0, 6000000.0, 14000000.0, 24000000.0, 36000000.0
    };

    if (limit >= 10) {
        int start_check = limit - 10;
        for (int i = 0; i < 10; ++i) {
            double val = a[start_check + i];
            double expected = expected_pattern[i];
            if (fabs(val - expected) > 1.0) {
                return 0;
            }
        }
    }
    
    //checking if there are expected times of periods in a
    int full_periods = limit / 10;
    int expected_zero_count = 2 * full_periods;
    int expected_other_count = full_periods;
    
    int count_zero = 0;
    int count_1m = 0;
    int count_4m = 0;
    int count_9m = 0;
    int count_16m = 0;
    int count_6m = 0;
    int count_14m = 0;
    int count_24m = 0;
    int count_36m = 0;
    int unexpected_count = 0;

    for(int i = 0; i < limit; ++i) {
        double val = a[i];
        double tol = 1.0;
        
        if (fabs(val - 0.0) <= tol) count_zero++;
        else if (fabs(val - 1000000.0) <= tol) count_1m++;
        else if (fabs(val - 4000000.0) <= tol) count_4m++;
        else if (fabs(val - 9000000.0) <= tol) count_9m++;
        else if (fabs(val - 16000000.0) <= tol) count_16m++;
        else if (fabs(val - 6000000.0) <= tol) count_6m++;
        else if (fabs(val - 14000000.0) <= tol) count_14m++;
        else if (fabs(val - 24000000.0) <= tol) count_24m++;
        else if (fabs(val - 36000000.0) <= tol) count_36m++;
        else unexpected_count++;
    }
    
    if (count_zero == expected_zero_count &&
        count_1m == expected_other_count &&
        count_4m == expected_other_count &&
        count_9m == expected_other_count &&
        count_16m == expected_other_count &&
        count_6m == expected_other_count &&
        count_14m == expected_other_count &&
        count_24m == expected_other_count &&
        count_36m == expected_other_count &&
        unexpected_count == 0) {
        return 1;
    } else {
        return 0;
    }
}

int main(int argc, char* argv[]) {

    if (argc < 2) {
        printf("Usage: %s <size>\n", argv[0]);
        exit(1);
    }

	int repetitions = 1000000;
	int size = atoi(argv[1]);

	double *a = calloc(size, sizeof(double));
	double *b = malloc(sizeof(double)*size);
	double *c = malloc(sizeof(double)*size);
    char *ver = "False";

	for(int j = 0; j < size; ++j) {
        b[j] = (double)(j%5);
    }

	for(int j = 0; j < size; ++j) {
        c[j] = (double)(j%10);
    }

    struct timespec start, end;
    clock_gettime(CLOCK_MONOTONIC, &start);
	//vectorizable part
	for(int run = 0; run < repetitions; ++run) {
		#pragma omp simd
		for(int i = 0; i < size; ++i) {
			a[i] += b[i] * c[i];
		}
	}
    clock_gettime(CLOCK_MONOTONIC, &end);
    double elapsed_time = (end.tv_sec - start.tv_sec) + (end.tv_nsec - start.tv_nsec) / 1e9;

    if(verification(a, size) == 1) ver = "True";

	// for the last run pattern of a is 0 1000000 4000000 9000000 16000000 0 6000000 14000000 24000000 36000000
	printf("The pattern [0 1000000 4000000 9000000 16000000 0 6000000 14000000 24000000 36000000] should be found size/10 times in a which is: %s\n", ver);
    printf("verification: %s\n", ver);
    printf("time: %f\n", elapsed_time);

    free(a);
    free(b);
    free(c);
    return 0;
}