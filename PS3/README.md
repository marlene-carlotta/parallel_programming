# Parallel programing – Proseminar 3
---

## Exercise 1

### Open the mandelbrot/mandelbrot.c file and implement the sequential calc_mandelbrot function with the help of the provided pseudocode.
### Check out the generated image mandelbrot.png to see if you implemented the algorithm correctly.

for implementation see mandelbrot.c

<p align="center">
  <img src="Ex1/mandelbrot.png" width="600">
  <br>
  <em>Figure 1: Mandelbrot picture generated from mandelbrot.c</em>
</p>

### How would you improve program performance?
- compilation flags (e.g. Ofast)
- take advantage of the symmetry with respect to the x-axis(calculate one part and simply mirror it)

### Can you think of a way to parallelize this algorithm?
- calculation in parallel for each pixel (for GPU)
- calculation of each outer for-loop can be done in parallel -> dpossibleoable for CPU, leads to parallelism but not that much overhead

---

## Exercise 2

### Compare running the two programs with 6 threads on 6 cores of the same processor or 6 cores on different processors. What does the execution time show, and why?

<p align="center">
  <img src="Ex2/Table_fs_fs2.png" width="400">
  <br>
  <em>Table 1: Comparison of false_sharing and false_sharing_2 with 6 threads und 6 cores on 1 and on 2 processors.</em>
</p>

- false_sharing slower than false_sharing_2
  - false_sharing allocates 1 int size (4 bytes) for each entry of sum
  - this results in all entries of sum being in the same cache line (CPUs load and write memory in 64-byte cache lines)
  - if a thread wants to write in their array field (e.g. sum[0]) a whole cache line is owned exclusively but the other entres of sum are in the same cache line so no other thread is able to write in their array entry

- false_sharing is slower when its executed on 2 different processors
  - because of the priciple that every thread has to get the whole cache line the different threads have to wait for each other
  - with 1 processor the cache line is transferred via the L3 cache (same processor)
  - with 2 processors the cache line is transferred via the hardware in between the e processors which is much slower

- false_sharing2 is the same for 1 and 2 processors
  - cache lines dont have to be transferred and waited for because every entry of sum lies in its own dedicated cache line
  - because there has to be no data exchange between the threads the is no difference if the threads are divided on 1 or 2 processors 

### Compare a general run of perf stat to get a high-level overview (i.e. perf stat <path/to/your/program>). Can you spot any significant differences in the measurements?

- instructions is almost the same around 2.4 billion
- stalled-cycles-backend (waisted cycles because of waiting for ressources): 
  - $\approx$ 10% for false sharing 2
  - $\approx$ 14% for false sharing with 1 processor
  - $\approx$ 27% for false sharing with 2 processors
- instructions per cycle
  - $\approx$ 0.66 for false sharing 2
  - $\approx$ 0.46 for false sharing with 1 processor
  - $\approx$ 0.37 for false sharing with 2 processors

### Get more detailed information by specifically looking at cache events

<p align="center">
  <img src="Ex2/cache_misses_comparison.png" width="800">
  <br>
  <em>Figure 2: Cache misses for L1 and LLC for false sharing and false sharing 2</em>
</p>

- much less L1-Cache misses for false sharing 2 because there is not much interaction between the threads
- most LLC misses for false sharing with multiple processors because the cache line has to switch between processors and is not stored at L3-Cache anymore
- not much LLC misses for false sharing 2 because every thread remains with its own cache line that stores its own entry of sum