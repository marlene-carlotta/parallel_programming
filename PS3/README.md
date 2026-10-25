# Parallel programing – Proseminar 3
---

## Exercise 1

### Open the mandelbrot/mandelbrot.c file and implement the sequential calc_mandelbrot function with the help of the provided pseudocode.
### Check out the generated image mandelbrot.png to see if you implemented the algorithm correctly.

for implementation see mandelbrot.c

<p align="center">
  <img src="mandelbrot.png" width="600">
  <br>
  <em>Figure 1: Mandelbrot picture generated from mandelbrot.c</em>
</p>

### How would you improve program performance?
- compilation flags (e.g. Ofast)
- take advantage of the symmetry with respect to the x-axis(calculate one part and simply mirror it)

### Can you think of a way to parallelize this algorithm?
- calculation in parallel for each pixel (for GPU)
- calculation of each outer for-loop can be done in parallel -> dpossibleoable for CPU, leads to parallelism but not that much overhead