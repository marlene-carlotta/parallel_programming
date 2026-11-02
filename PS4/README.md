# Parallel programing – Proseminar 4
---

## Exercise 1

### Implement a parallelized version of the mandelbrot calculation using Posix Threads

- see Ex1/mandelbrot_pthread.c

### Benchmark your implementation using 1, 2, 4, 8 and 12 threads

<p align="center">
  <img src="Ex1/table_mandelbrot_pthread.png" width="400">
  <br>
  <em>Table 1: mandelbrot with 1,2,3,8,12 threads</em>
</p>

<p align="center">
  <img src="Ex1/mandelbrot_scaling.png" width="1000">
  <br>
  <em>Figure 1: mandelbrot with 1,2,3,8,12 threads; time, speedup, efficiency</em>
</p>

- **Execution time**: decreases constantly from 9.81s to 1.81s -> effective parallel scaling
- **Speedup**: near linear speedup for 1-2 threads, then speedup decreases (workload imbalance, communication overload)
- **Efficiency**: near 100% for 1-2 threads then 40% decrease: workload imbalance?

---

## Execise 2

### For both implementations, give a function f to calculate the number of data cache read misses.

- difference of functions: first one loops through y first and then through x, second one the other way around

<p align="center">
  <img src="Ex2/cache_vis.JPG" width="800">
  <br>
  <em>Figure 1: Cache load visualization for matrix multiplication</em>
</p>

- **What is given**:
	- int32_t -> int is 4 bytes
	- Cache line: *s* byte
	- results in $\frac{s}{4}$ numbers per cache line
	- one matrix has $n*x$ numbers -> $2n^2$ for both matrices

***Code 1***	
- **Logic:** because the first loop is through y the next computation always need a different cache line -> every number is a miss
- **Formular:** $2n^2$

***Code 2***	
- **Logic:** because the first loop is through x the computation needs always the next number in the same cache line for the next computation
- **Formular:** $\frac{total numbers}{numbers per cache line}$
- **Formular:** $\frac{2n^2}{\frac{s}{4}} = \frac{8n^2}{s}}$