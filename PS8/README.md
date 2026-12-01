# Parallel programing – Proseminar 8
---

## Exercise 1

### Compile the given program analysis.c with gcc 12.2.0 (module load  gcc/12.2.0-gcc-8.5.0-p4pe45v) and the flags -O2 -ftree-vectorize -fopt-info-vec-all-internals.

### Examine the output. What information about dependence analysis can you find in the output? Can you identify any information pointing to successful or unsuccessful vectorization? Does the compiler perform any analysis beyond checking for dependencies and semantic correctness? What are your findings?

**Dependence analysis**:
- vect_analyze_data_ref_dependences indicates the dependencies
- for loop 1 (a[i] = argc;): no dependencies found
- for loop 4 (a[i] = a[i%argc];): missed:  bad data dependence
    - possible read after write dependency because i%argc is not affine
    - e.g. with argc=3 and vectorsize 4:  a[2%3] = a[2] writes to a[2] and a[5%3] = a[2] writes to a[5] -> so a[2] has to be done bfore a[5]

**Successfull/Unsuccessful vectorization**:
- *Loop 1 (a[i] = argc)*: note:  LOOP VECTORIZED (optimized: loop vectorized using 16 byte vectors)
- *Loop 4 a[i] = a[i%argc]*: missed: couldn't vectorize loop (vect_analyze_data_ref_dependences failed)
- *Loop 5 printf*: missed: couldn't vectorize loop (loop contains function calls or data references that cannot be analyzed)

- *Loop 2 and 3*
    - b[i] = a[i]: a gets copied to b by memcpy (decided before vectorization was investigated)
    - a[i-4] = a[i]: uses memmove (decided before vectorization was investigated)

**Beyond Analysis**:
    - checking if niters is given -> computing new loop iterations (=== get_loop_niters ===)
    - getting the vectorization factor (how many iterations per step)
    - cost modell: Calculated minimum iters for profitability

---

## Exercise 2

### Investigate the given code excerpt. Can this code be safely parallelized manually? Can this code be safely parallelized by the compiler?

```c
void copy(double* x, double* y) {
    for(int i = 0; i < 1024; i++) {
        x[i] = y[i];
    }
}
```

- not safe because it is not clear where x and y are pointing to

<p align="center">
  <img src="example_alias.JPG" width="600">
  <br>
  <em></em>
</p>

- safely parallelizable if the developer knows x and y are disjunct
- tell compiler with restrict or #pragma omp simd
- GCC uses Loop Versioning -> parallel and non parallel version decided during runtime

### Normalize the following loop nest:

```c
for (int i=4; i<=N; i+=9) {
    for (int j=0; j<=N; j+=5) {
        A[i] = 0;
    }
}
```

<p align="center">
  <img src="norm.JPG" width="600">
  <br>
  <em></em>
</p>

```c
int limit_i = (N - 4) / 9 + 1;
int limit_j = N / 5 + 1;

for (int i_norm = 0; i_norm < limit_i; i_norm++) {
    for (int j_norm = 0; j_norm < limit_j; j_norm++) {
        int i = 4 + 9 * i_norm;
        A[i] = 0;
    }
}
```

### Does the following code excerpt hold any dependencies? If not, how would you parallelize it? If yes, what are the distance and direction vectors?

```c
for(int i = 1; i < N; i++) {
    for(int j = 1; j < M; j++) {
        for(int k = 1; k < L; k++) {
            a[i+1][j][k-1] = a[i][j][k] + 5;
        }
    }
}
```

<p align="center">
  <img src="dependencies.JPG" width="600">
  <br>
  <em></em>
</p>

```c
for(int i = 1; i < N; i++) {
    #pragma omp parallel for collapse(2)
    for(int j = 1; j < M; j++) {
        for(int k = 1; k < L; k++) {
            a[i+1][j][k-1] = a[i][j][k] + 5;
        }
    }
}
```