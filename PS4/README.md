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
- **Logic:** because the first for-loop is through y the next computation always need a different cache line -> every number is a miss
- **Formular:** $2n^2$

***Code 2***	
- **Logic:** because the first loop is through x the computation needs always the next number in the same cache line for the next computation
  - cache hits are only restricted by the number that fits into one cache line
- **Formular:** $\frac{\text{total numbers}}{\text{numbers per cache line}}$
- **Formular:** $\frac{2n^2}{\frac{s}{4}} = \frac{8n^2}{s}$

### Use the two snippets to implement two versions of the Hadamard product.
- see Ex2/hadamard_1.c, Ex2/hadamard_2.c

### Log into the LCC3 cluster and analyze the cache behavior of the implementations using cachegrind and perf. Can you validate your theoretical findings? Compare the results of both tools.

- for **cachegrind:**
 ```c
  ==224673== Cachegrind, a high-precision tracing profiler
  ==224673== Copyright (C) 2002-2017, and GNU GPL'd, by Nicholas Nethercote et al.
  ==224673== Using Valgrind-3.22.0 and LibVEX; rerun with -h for copyright info
  ==224673== Command: ./hadamard_1 2000
  ==224673== 
  --- Version 1: Col-Major (Dimension: 2000x2000) ---
  Matrix completely computed.
  ==224673== 
  ==224673== I refs:        96,337,405
  0.57user 0.03system 0:00.62elapsed 96%CPU (0avgtext+0avgdata 122692maxresident)k
  0inputs+24outputs (0major+5657minor)pagefaults 0swaps
  ==224750== Cachegrind, a high-precision tracing profiler
  ==224750== Copyright (C) 2002-2017, and GNU GPL'd, by Nicholas Nethercote et al.
  ==224750== Using Valgrind-3.22.0 and LibVEX; rerun with -h for copyright info
  ==224750== Command: ./hadamard_2 2000
  ==224750== 
  --- Version 1: Row-Major (Dimension: 2000x2000) ---
  Matrix completely computed.
  ==224750== 
  ==224750== I refs:        80,351,416
  0.42user 0.03system 0:00.47elapsed 97%CPU (0avgtext+0avgdata 123508maxresident)k
  0inputs+24outputs (0major+5616minor)pagefaults 0swaps
 ```

 - comparision between ~96 million instructions and ~80 million instruction shows, that second code batch needed way less instructions (less cacheline loading)

- for **perf:**

 ```c
--- Version 1: Col-Major (Dimension: 2000x2000) ---
Matrix completely computed.

 Performance counter stats for './hadamard_1 2000':

         1,008,545      LLC-load-misses:u                                           
           471,836      LLC-store-misses:u                                          

       0.064403158 seconds time elapsed

       0.045203000 seconds user
       0.018653000 seconds sys


0.06user 0.02system 0:00.11elapsed 78%CPU (0avgtext+0avgdata 95468maxresident)k
0inputs+0outputs (0major+3178minor)pagefaults 0swaps
--- Version 1: Row-Major (Dimension: 2000x2000) ---
Matrix completely computed.

 Performance counter stats for './hadamard_2 2000':

           608,923      LLC-load-misses:u                                           
               306      LLC-store-misses:u                                          

       0.035247733 seconds time elapsed

       0.016352000 seconds user
       0.018470000 seconds sys


0.03user 0.02system 0:00.06elapsed 98%CPU (0avgtext+0avgdata 95404maxresident)k
0inputs+0outputs (0major+3179minor)pagefaults 0swaps
 ```

 - code 2(row based) was nearly twice as fast as code 1
 - ~2 times as much LCC load misses and ~1500 times as much store misses for code 1
 - shows second code has way less cache misses than first one

- the theoretical findings can be validated as code 2 performed better in all metrics than code 1 (time, cache misses, number of instructions)

---
Disclaimer: The result-finding was supported by Gemini 3.8 flash