#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
#include <xmmintrin.h>

int verification(float *a, int size) {
    int limit = (size / 10) * 10;

    //checking if the last pattern is correct
    float expected_pattern[10] = {
        0.0f, 1000000.0f, 4000000.0f, 9000000.0f, 16000000.0f,
        0.0f, 6000000.0f, 14000000.0f, 24000000.0f, 36000000.0f
    };

    if (limit >= 10) {
        int start_check = limit - 10;
        for (int i = 0; i < 10; ++i) {
            float val = a[start_check + i];
            float expected = expected_pattern[i];
            if (fabsf(val - expected) > 1.0f) {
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
        float val = a[i];
        float tol = 1.0f;
        
        if (fabsf(val - 0.0f) <= tol) count_zero++;
        else if (fabsf(val - 1000000.0f) <= tol) count_1m++;
        else if (fabsf(val - 4000000.0f) <= tol) count_4m++;
        else if (fabsf(val - 9000000.0f) <= tol) count_9m++;
        else if (fabsf(val - 16000000.0f) <= tol) count_16m++;
        else if (fabsf(val - 6000000.0f) <= tol) count_6m++;
        else if (fabsf(val - 14000000.0f) <= tol) count_14m++;
        else if (fabsf(val - 24000000.0f) <= tol) count_24m++;
        else if (fabsf(val - 36000000.0f) <= tol) count_36m++;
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

	float *a = calloc(size, sizeof(float));
	float *b = malloc(sizeof(float)*size);
	float *c = malloc(sizeof(float)*size);
    char *ver = "False";

	for(int j = 0; j < size; ++j) {
        b[j] = (float)(j%5);
    }

	for(int j = 0; j < size; ++j) {
        c[j] = (float)(j%10);
    }

    struct timespec start, end;
    clock_gettime(CLOCK_MONOTONIC, &start);
	//vectorizable part
	int i = 0;
	int limit = (size / 4) * 4;
	for(int run = 0; run < repetitions; ++run) {
		for(i = 0; i < limit; i += 4) {
			// load a[i] b[i] c[i] to SIMD register
			__m128 va = _mm_load_ps(&a[i]);
			__m128 vb = _mm_load_ps(&b[i]);
			__m128 vc = _mm_load_ps(&c[i]);

			// multiply b and c
			__m128 vmul = _mm_mul_ps(vb, vc);

			// add the multiplication to a
			__m128 vadd = _mm_add_ps(va, vmul);

			// store the addtition back to a
			_mm_store_ps(&a[i], vadd);
		}
		//rest if its not a multiply of 4
		for(; i < size; i++){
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