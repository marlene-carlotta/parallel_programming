# Parallel programing – Proseminar 8
---

## Exercise 1

### Write a sequential program that computes a[i] += b[i] * c[i] for three float vectors a, b, and c. Compile this program on LCC3 with gcc 12.2.0 using -O1 and measure the execution time of the computation only for several problem sizes.

- compiling: gcc -O1 -Wall -Wextra -pedantic -lm vector.c -o vector

```c
for(int j = 0; j < size; ++j) {
        b[j] = (float)(j%5);
    }

	for(int j = 0; j < size; ++j) {
        c[j] = (float)(j%10);
    }
t
	for(int run = 0; run < repetitions; ++run) {
		for(int i = 0; i < size; ++i) {
			a[i] += b[i] * c[i];
		}
	}
```

**Output**

```c
  -> Size: 1000 | Time: 1.317388 s | Verification: True
  -> Size: 10000 | Time: 13.110319 s | Verification: True
  -> Size: 100000 | Time: 132.513016 s | Verification: True
```

### Try to use auto-vectorization in the compiler to vectorize the computation. Investigate which flag(s) to use for that, and try to limit your compiler change to only enable vectorization but not any other optimizations. Measure the execution time for the same problem sizes as before and compute the respective speedups. What can you observe in terms of performance? Is the result still correct? Does varying the problem size affect the performance gain or loss?

- compiling: gcc -O1 -Wall -Wextra -pedantic -lm vector.c -o vector -ftree-vectorize

**Output**

```c
  -> Size: 1000 | Time: 0.329169 s | Verification: True
  -> Size: 10000 | Time: 3.784098 s | Verification: True
  -> Size: 100000 | Time: 55.895125 s | Verification: True
```

- **Speedup:** 
	- 1.317388/0.329169 = ~4x for problem size 1000
	- 13.110319/3.784098 = ~3.46x for problem size 10000
	- 132.513016/55.895125 = ~2,37x for problem size 100000

<p align="center">
  <img src="speedup_plot_1.png" width="600">
  <br>
  <em></em>
</p>

- **Observation:**
	- vectorization is always faster
	- probably 4 iterations are processed in onevectorized operation
	- *-fopt-info-vec-optimized* shows: vector.c:83:20: optimized: loop vectorized using 16 byte vectors -> makes sense because one float is 4 bytes
	- results are still correct (Verification showed: True)
	- the bigger the problem size the smaller the speedup 
	-> memory bound probably because the arrays a, b and c are getting to bis to be stored only in L1/L2 Caches and have to be stored in the RAM; even if the computation is faster the memory read and write is still slow

### Use perf to further investigate the origin of any performance difference you might observe.

- *FP_COMP_OPS_EXE.SSE_FP_PACKED* -> all vectorized floating point operations
- *FP_COMP_OPS_EXE.SSE_FP_SCALAR* -> all scalar flop
- *FP_COMP_OPS_EXE.SSE_SINGLE_PRECISION* -> all single precision operations

- **For not vectorized (problem size: 1000)**: 
	- *FP_COMP_OPS_EXE.SSE_FP_PACKED*: 0
	- *FP_COMP_OPS_EXE.SSE_FP_SCALAR*: 2,000,019,849
	- *FP_COMP_OPS_EXE.SSE_SINGLE_PRECISION*: 2,000,018,853

- **For vectorized (problem size: 1000)**: 
	- *FP_COMP_OPS_EXE.SSE_FP_PACKED*: 500,004,961
	- *FP_COMP_OPS_EXE.SSE_FP_SCALAR*: 3,662
	- *FP_COMP_OPS_EXE.SSE_SINGLE_PRECISION*: 500,009,203

- Total operations 4 times as high -> 4 operations at once with vectorized
- packed is 0 for no vectorization

---

## Exercise 2

### Vectorize your sequential program using OpenMP. Do not use any OpenMP thread-based parallelism.

```c
	for(int run = 0; run < repetitions; ++run) {
        #pragma omp simd
		for(int i = 0; i < size; ++i) {
			a[i] += b[i] * c[i];
		}
	}
```

### Compile your OpenMP-vectorized code with -O1 but without any compiler flags for auto-vectorization and compare its performance for the problem size 2048 to both the sequential version and the compiler-vectorized version.

- compile: gcc -O1 -fopenmp vector.c -o vector_omp -lm

- **Problem Size 2048***
	- *Sequential*: 2.695516
	- *auto-vect*: 0.512031
	- *omp vect*: 0.511191
	- omp vectorization is almost equal to auto vectorization -> not much more to vectorize in the code probably
	- result still correct

### Verify any findings using perf as described in Exercise 1.

- **For auto-vectorized (problem size: 2048)**: 
	- *FP_COMP_OPS_EXE.SSE_FP_PACKED*: 1,024,013,784
	- *FP_COMP_OPS_EXE.SSE_FP_SCALAR*: 7,421
	- *FP_COMP_OPS_EXE.SSE_SINGLE_PRECISION*: 1,024,020,252

- **For omp-vectorized (problem size: 2048)**: 
	- *FP_COMP_OPS_EXE.SSE_FP_PACKED*: 1,024,012,501
	- *FP_COMP_OPS_EXE.SSE_FP_SCALAR*: 11,512
	- *FP_COMP_OPS_EXE.SSE_SINGLE_PRECISION*: 1,024,017,697

- -> no big difference of vectorized operations from auto vectorization and om vectorization

### Repeat the sequential and OpenMP executions when changing the data type from float to double. What can you observe?

- **Baseline**:
	- *float*
	```c
	-> Size: 1000 | Time: 1.317388 s | Verification: True
	-> Size: 10000 | Time: 13.110319 s | Verification: True
	-> Size: 100000 | Time: 132.513016 s | Verification: True
	-> Size: 2048 | Time: 2.695516 s | Verification: True
	```

	- *double*
	```c
	-> Size: 1000 | Time: 1.319597 s | Verification: True
	-> Size: 10000 | Time: 13.322394 s | Verification: True
	-> Size: 100000 | Time: 148.301430 s | Verification: True
	-> Size: 2048 | Time: 2.708627 s | Verification: True
	```
- **OMP**
	- *float*
	```c
	-> Size: 1000 | Time: 0.329778 s | Verification: True
	-> Size: 10000 | Time: 3.786452 s | Verification: True
	-> Size: 100000 | Time: 56.217323 s | Verification: True
	-> Size: 2048 | Time: 0.511191 s | Verification: True
	```

	- *double*
	```c
	-> Size: 1000 | Time: 0.501697 s | Verification: True
	-> Size: 10000 | Time: 8.272695 s | Verification: True
	-> Size: 100000 | Time: 112.628885 s | Verification: True
	-> Size: 2048 | Time: 1.574191 s | Verification: True
	```

- **Observations:**
	- for the *sequential* programm especially for small sizes the numbers are almost the same (e.g. 1000: 1.317388s vs 1000: 1.319597s)
	- for size: 100000 the time with double is slower (132.513016s vs 148.301430s) probably because with double one number is 8 Byte instead of 4 with float -> the numbers get too big for the caches and have to be stored and loaded from main memory

	- for *omp vectorized* the time is much slower when working with doubles -> around double the time from floats (e.g. 100000: 56.217323s vs 100000: 112.628885) -> float has 4 bytes and double 8 bytes so instead of 4 operations with floats only 2 with doubles can be done in one cycle

### How does the solution for this Exercise compare to Exercise 1? Are there any advantages or disadvantages?

- **auto-vect**:
```c
  -> Size: 1000 | Time: 0.329169 s | Verification: True
  -> Size: 10000 | Time: 3.784098 s | Verification: True
  -> Size: 100000 | Time: 55.895125 s | Verification: True
  -> Size: 2048 | Time: 0.512031 s | Verification: True
```
- *advantages*:
	- no code changes
	- automatically analysing code
- *disatvantages*:
	- lack of control
	- potentially very cautious
	- copiler dependant

- **omp-vect**:
```c
  -> Size: 1000 | Time: 0.329778 s | Verification: True
  -> Size: 10000 | Time: 3.786452 s | Verification: True
  -> Size: 100000 | Time: 56.217323 s | Verification: True
  -> Size: 2048 | Time: 0.511191 s | Verification: True
```

- *advantages*:
	- explicit control
	- user can logically derive good strategies
- *disatvantages*:
	- potential layer 8 problem -> misuse
	- requires code modification (time-consuming)

- time is pretty much the same -> vectorizing the for loop is potentially almost everything that can be vectorized by auto-vectorization

---

## Exercise 3

### Vectorize your code for float types using the gcc-specific intrinsic functions _mm_load_ps, _mm_add_ps, _mm_mul_ps, and _mm_store_ps. Do not forget to include the respective header xmmintrin.h.

- compile: gcc -O1 -Wall -Wextra -pedantic -lm vector_man.c -o vector_man

```c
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
```
### Compare its performance for your set of problem sizes to your previous code versions. What can you observe? Is the result still correct?

- **Baseline**:
```c
  -> Size: 1000 | Time: 1.317388 s | Verification: True
  -> Size: 10000 | Time: 13.110319 s | Verification: True
  -> Size: 100000 | Time: 132.513016 s | Verification: True
  -> Size: 2048 | Time: 2.695516 s | Verification: True
```

- **auto-vect**:
```c
  -> Size: 1000 | Time: 0.329169 s | Verification: True
  -> Size: 10000 | Time: 3.784098 s | Verification: True
  -> Size: 100000 | Time: 55.895125 s | Verification: True
  -> Size: 2048 | Time: 0.512031 s | Verification: True
```

- **omp-vect**:
```c
  -> Size: 1000 | Time: 0.329778 s | Verification: True
  -> Size: 10000 | Time: 3.786452 s | Verification: True
  -> Size: 100000 | Time: 56.217323 s | Verification: True
  -> Size: 2048 | Time: 0.511191 s | Verification: True
```

- **man-vect**:
```c
  -> Size: 1000 | Time: 0.336949 s | Verification: True
  -> Size: 10000 | Time: 3.868478 s | Verification: True
  -> Size: 100000 | Time: 55.999657 s | Verification: True
  -> Size: 2048 | Time: 0.676732 s | Verification: True
```

- times are pretty similar to the other vectorization methods
- verification is still true

### Verify any findings using perf as described in Exercise 1

- **For omp-vectorized (problem size: 2048)**: 
	- *FP_COMP_OPS_EXE.SSE_FP_PACKED*: 1,024,012,501
	- *FP_COMP_OPS_EXE.SSE_FP_SCALAR*: 11,512
	- *FP_COMP_OPS_EXE.SSE_SINGLE_PRECISION*: 1,024,017,697

- **For manually-vectorized (problem size: 2048)**: 
	- *FP_COMP_OPS_EXE.SSE_FP_PACKED*: 1,024,017,670
	- *FP_COMP_OPS_EXE.SSE_FP_SCALAR*: 11,525
	- *FP_COMP_OPS_EXE.SSE_SINGLE_PRECISION*: 1,024,015,233

- verifying that almost the same operations were packed and scalar for omp vectorized and manually vectorized -> times being similar makes sense

### Are there any advantages or disadvantages?

- *advantages*:
	- absolut control -> literally giving hardware instructions
	- guaranteed vectorization
	- programming the vectorization implicits less errors because you have to think it through
- *disatvantages*:
	- complex and poor readability
	- hard to find bugs
	- probably the most time consuming