# Parallel programing – Proseminar 6
---

## Exercise 1

### Implement three parallel versions of Monte Carlo Pi approximation using OpenMP and the provided serial implementation ex1/serial.c with the constructs: critical section, atomic statement, reduction clause

- see critical.c, atomic.c, reduction.c

### Benchmark your parallel implementations with 1, 4, 8 and 12 threads on LCC3 using n=700000000 using OpenMP's time measurement function. What can you observe? How and why do these constructs differ?

<p align="center">
  <img src="Ex1/runtime_vs_threads_rand.png" width="600">
  <br>
  <em>Figure 1: Comparing runtime vs. threads for critical, atomic, reduction</em>
</p>

- All of the *parallel versions* take much! longer (even for one thread) than the *sequential* version
	- apparently the normal rand function includes a global variable with a mutex so only one thread can use it per time -> its not working in parallel<br>&nbsp;
- *critical* is the slowest version (average ~11.0 times slower than serial)
- *atomic* less slow (average ~10.0 times slower than serial)
- *reduction* less slow (average ~9.1 times slower than serial)<br>&nbsp;
- *critical* includes a mutex for the count varable so only one thread can access it per time
- *atomic* uses a hardware lock which is faster than the mutex
- *reduction* lets every thread have its own count variable and only sums it at the end -> no locks every thread can fill count in parallel

<p align="center">
  <img src="Ex1/runtime_vs_threads_rand_r.png" width="600">
  <br>
  <em>Figure 2: Comparing runtime vs. threads for critical, atomic, reduction</em>
</p>

- with *rand_r* every thread has its own seed an variables to compute the random variables -> no mutex
- with rand_r critical is ~1.7 times faster on average, atomical ~9 times and reduction ~130.7 times (in comparision to the rand() version)
- *critical* and *atomic* are still slower with growing threads -> the software/hardware locks on count still influence the algorithm too much
- for *reduction* the parallelity is taken advantage of because every thread computes its own random variables and its own count -> no locks