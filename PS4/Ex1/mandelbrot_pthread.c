#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <pthread.h>

// Include that allows to print result as an image
#define STB_IMAGE_WRITE_IMPLEMENTATION
#include "stb_image_write.h"

// Default size of image
#define X 1280
#define Y 720
#define MAX_ITER 10000

// define number of threads and var for threads
#define NUM_THREADS 12
typedef struct {
    int start_y;
    int end_y;
    uint8_t (*image)[X];
} ThreadData;

void* calc_mandelbrot_slice(void* arg) {
	ThreadData* data = (ThreadData*)arg;

	for(int py = data->start_y; py < data->end_y; py++){
		for(int px = 0; px < X; px++) {

			double x = 0;
			double y = 0;
			double cx = -2.5 + ((double)px/X) * 3.5;
			double cy = -1 + ((double)py/Y) * 2;
			int iteration = 0;

			while (x*x + y*y <= 4 && iteration < MAX_ITER) {
				double x_tmp = x*x - y*y + cx;
				y = 2*x*y + cy;
				x = x_tmp;
				iteration++;
			}

			uint8_t norm_iteration = ((double)iteration/MAX_ITER) * 255;
			data->image[py][px] = norm_iteration;
		}
	}
	return NULL;
}

int main() {
	uint8_t image[Y][X];

	// initialize threads and thread data
	pthread_t threads[NUM_THREADS];
    ThreadData thread_data[NUM_THREADS];

	int rows_per_thread = Y / NUM_THREADS;

	// do calc_mandelbrot_slice for every thread
	for (int i = 0; i < NUM_THREADS; i++) {
        thread_data[i].start_y = i * rows_per_thread;
        thread_data[i].end_y = (i == NUM_THREADS - 1) ? Y : (i + 1) * rows_per_thread;
        thread_data[i].image = image;

        pthread_create(&threads[i], NULL, calc_mandelbrot_slice, &thread_data[i]);
    }

	// wait for all threads
    for (int i = 0; i < NUM_THREADS; i++) {
        pthread_join(threads[i], NULL);
    }

	const int channel_nr = 1, stride_bytes = 0;
	stbi_write_png("mandelbrot.png", X, Y, channel_nr, image, stride_bytes);
	return EXIT_SUCCESS;
}