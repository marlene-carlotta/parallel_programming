#include <stdio.h>
#include <stdlib.h>
#include <omp.h>
#include <stdbool.h>
#include <math.h>

void reset_arrays(int *x, int *y, int *z, int n) {
    srand(42);
    for (int i = 0; i < n; i++) x[i] = rand();
    
    srand(187);
    for (int i = 0; i < n; i++) y[i] = rand();
    
    srand(7);
    for (int i = 0; i < n; i++) z[i] = rand();
}

int main(int argc, char* argv[]) {
	if(argc < 2){
		printf("Wrong number of arguments; needs: <function_call> <n>");
		return 1;
	}

	// get variables 
	int n = atoi(argv[1]);
	int *x = malloc(n * sizeof(int));
	int *y = malloc(n * sizeof(int));
	int *z = malloc(n * sizeof(int));
	bool twice = true;

	/* --------------- Code Snippet a --------------- */
	// without omp
	reset_arrays(x,y,z,n);
	double start = omp_get_wtime(); 
	double factor = 1;
	for (int i=0; i < n; i++) {
		x[i] = factor * y[i];
		factor = factor / 2;
	}
	double end = omp_get_wtime(); 
	printf("Code snippet a: %f seconds\n", end-start);

	// with omp
	reset_arrays(x,y,z,n);
	start = omp_get_wtime(); 
	#pragma omp parallel
	{
		int tid = omp_get_thread_num();
		int num_threads = omp_get_num_threads();
		int chunk = n / num_threads;
		int start = tid * chunk;
		int end = (tid == num_threads - 1) ? n : start + chunk;

		double factor = pow(0.5, start);

		for (int i = start; i < end; i++) {
			x[i] = factor * y[i];
			factor *= 0.5;
		}
	}
	end = omp_get_wtime(); 
	printf("Code snippet a with omp: %f seconds\n", end-start);

	/* --------------- Code Snippet b --------------- */
	// without omp
	reset_arrays(x,y,z,n);
	start = omp_get_wtime(); 
	for (int i = 1; i<n; i++) {
		x[i] = (x[i] + y[i-1]) / 2;
		y[i] = y[i] + z[i] * 3;
	}
	end = omp_get_wtime(); 
	printf("Code snippet b: %f seconds\n", end-start);

	// with omp
	reset_arrays(x,y,z,n);
	start = omp_get_wtime(); 
	#pragma omp parallel for
	for (int i = 1; i<n; i++) {
		y[i] = y[i] + z[i] * 3;
	}
	#pragma omp parallel for
	for (int i = 1; i<n; i++) {
		x[i] = (x[i] + y[i-1]) / 2;
	}
	end = omp_get_wtime(); 
	printf("Code snippet b with omp: %f seconds\n", end-start);

	/* --------------- Code Snippet c --------------- */
	//without omp
	reset_arrays(x,y,z,n);
	start = omp_get_wtime(); 
	x[0] = x[0] + 5 * y[0];
	for (int i = 1; i<n; i++) {
		x[i] = x[i] + 5 * y[i];
		if ( twice ) {
			x[i-1] = 2 * x[i-1];
		}
	}
	end = omp_get_wtime(); 
	printf("Code snippet c: %f seconds\n", end-start);

	//with omp
	reset_arrays(x,y,z,n);
	start = omp_get_wtime(); 
	if(twice){
		#pragma omp parallel for
		for (int i = 0; i<n-1; i++) {
			x[i] = 2 * (x[i] + 5 * y[i]);
		}
		x[n-1] =  x[n-1] + 5 * y[n-1];
	}
	else {
		#pragma omp parallel for
		for (int i = 0; i<n; i++) {
			x[i] = x[i] + 5 * y[i];
		}
	}
	end = omp_get_wtime(); 
	printf("Code snippet c with omp: %f seconds\n", end-start);

	free(x);
	free(y);
	free(z);
	return 0;

}