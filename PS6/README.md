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
- *critical* includes a mutex for the count variable so only one thread can access it per time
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

---

## Exercise 2

### Implement the Mandelbrot set calculation in OpenMP.

- see mandelbrot_openmp.c

### Use the loop scheduling methods discussed in the lecture, static, dynamic, guided and auto. Explain their differences and compare their performance. What can you observe? In addition, try the loop scheduling methods auto and runtime.

- **static**: iterations are divided into equal chunks and every thread gets the chunks assigned before starting the loop (round robin)
- **dynamic**: the iterations are divided into chunks but the threads request the next chunks themself (load balancing)
- **guided**: the chunks-size is proportional to the number of unassigned iterations devided to the number of threads -> starts with big chunks that get smaller with every iteration
- **auto**: the compiler takes over the scheduling

<p align="center">
  <img src="Ex2/mandelbrot_scheduler_comparison.png" width="600">
  <br>
  <em>Figure 3: Comparing the scheduler static, dynamic, guided, auto using runtime</em>
</p>

- static is the slowest one: naive approach not considering the workload of the threads
  - with mandelbrot some parts need to be calculated longer (until the termination criterion) so the workload needs to be considered
- guided is faster but auto an dynamic are the fastest
  - maybe auto is using the dynamic approach which devides into chunks evenly but lets the threads get the chunks themselves -> when one thread with less communication is ready it can demand the next chunk
  - maybe for guided the chunks are too big at the start so the workload imbalance that made static slower is the same for guided