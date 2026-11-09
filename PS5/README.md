# Parallel programing – Proseminar 4
---

## Exercise 1
### Examine ex1/ex1.c and explain what the code does from an abstract, high-level perspective. What should happen here?

- code works with two threads and data and flag
	- data works as payload and flag as "status"
	- thread 0 fills data with wanted payload and sets flag to 1
	- thread 1 waits for flag to be set to 1 and then prints data

### Compile this code with optimization level -O3. Run it in an interactive job (e.g. using salloc --exclusive --tasks-per-node=1 --cpus-per-task=1 srun --pty bash) in a loop many times (e.g. write a loop in bash that executes it 1000 times). Run this loop repeatedly. What can you observe?

- code locks, nothing happens to begin with

### Does this code require any #pragma omp flush directives? If it does, where are they necessary?

```c
#include <omp.h>
#include <stdio.h>

int main() {

    int data;
    int flag = 0;

    #pragma omp parallel num_threads(2)
    {

      if (omp_get_thread_num() == 0) {

          data = 42;

		  #pragma omp flush(data)

          flag = 1;

		  #pragma omp flush(flag)

      } else if(omp_get_thread_num() == 1) {
        
          int flag_val = 0;

          while (flag_val < 1) {
			#pragma omp flush(flag)
             
             flag_val = flag;

          }

		  #pragma omp flush(data)

          printf("flag=%d data=%d\n", flag, data);

      }

    }
    
    return 0;
}
```

- *omp flush* acts as an update (reading/writing) between threads of a specific variable -> write to shared memory and invalids cached values
- O3 sees: "flag" is not altered in this thread so the while loop is interpreted like while(true)
- *omp flush* resets the flag data so flag_val could be modified -> while loop can not be seen as while(true)

---

## Exercise 2

### Snippet 1

```c
a[0] = 0;
#pragma omp parallel for
for (i=1; i<N; i++) {
    a[i] = 2.0*i*(i-1);
    b[i] = a[i] - a[i-1];
}
```
- **Problem**: for loop is parallelized, but a[i-1] (from last loop) is accessed which is probably not already computed

- **Solution 1**: divide for loop into two loops
	- advantage: clean code
	- disatvantage: 2 for loops
```c
a[0] = 0;
#pragma omp parallel
{
    #pragma omp for
    for (int i=1; i<N; i++) {
        a[i] = 2.0*i*(i-1);
    }
    #pragma omp for
    for (int i=1; i<N; i++) {
        b[i] = a[i] - a[i-1];
    }
}
```
- **Solution 2**: b[i] can be computed without a[i-1]
	- advantage: only 1 for-loop
	- disadvantage: hard to see what b[i] is computing

given:
```math
a[i] = 2 \cdot i \cdot (i - 1)
```

```math
a[i-1] = 2 \cdot (i - 1) \cdot ((i - 1) - 1) = 2 \cdot (i - 1) \cdot (i - 2)
```

computing:
```math
\begin{aligned}
b[i] &= 2 \cdot i \cdot (i - 1) - 2 \cdot (i - 1) \cdot (i - 2) \\
     &= 2(i - 1) \cdot \Big( i - (i - 2) \Big) \\
     &= 2(i - 1) \cdot \Big( i - i + 2 \Big) \\
     &= 2(i - 1) \cdot 2 \\
     &= \mathbf{4(i - 1)}
\end{aligned}
```

```c
a[0] = 0;
#pragma omp parallel for
for (int i = 1; i < N; i++) {
    a[i] = 2.0 * i * (i - 1);
    b[i] = 4.0 * (i - 1);
}
```

---
### Snippet 2

```c
a[0] = 0;
#pragma omp parallel
{
    #pragma omp for nowait
    for (i=1; i<N; i++) {
        a[i] = 3.0*i*(i+1);
    }
    #pragma omp for
    for (i=1; i<N; i++) {
        b[i] = a[i] - a[i-1];
    }
}
```
- **Problem**: with nowait the threads are not waiting for loop 1 to be completed
	- ->possible problem with b[i] using a[i-1]

- **Solution**: delete nowait

---
### Snippet 3

```c
#pragma omp parallel for default(none)
for (i=0; i<N; i++) {
    x = sqrt(b[i]) - 1;
    a[i] = x*x + 2*x + 1;
}
```
- **Problem**:
	- with default(none) the privacy of every variable has to be set (which is not done)
	- just deleting it results in x being shared, but a[i] needs x so it should not be overwritten by one thread if another ne uses it

- **Solution 1**: setting x private and everything else shared or initializing x in the loop
```c
#pragma omp parallel for default(none) shared(a, b, N) private(x)
for (int i=0; i<N; i++) {
    x = sqrt(b[i]) - 1;
    a[i] = x*x + 2*x + 1;
}
```

- **Solution 2***: the loop results mathematically in a[i]=b[i]

---
### Snippet 4

```c
f = 2;
#pragma omp parallel for private(f,x)
for (i=0; i<N; i++) {
    x = f * b[i];
    a[i] = x - 7;
}
a[0] = x; 
```
- **Problem**: f and x are private
	- all threads get an own f and x which results in f not being initialized and no x is set for the last code line

- **Solution**: f is shared (initialized for every thread) and x is lastprivate so what x would be in an sequential program
```c
f = 2;
#pragma omp parallel for shared(f) lastprivate(x)
for (int i=0; i<N; i++) {
    x = f * b[i];
    a[i] = x - 7;
}
a[0] = x;
```
---
### Snippet 5

```c
sum = 0; 
#pragma omp parallel for
for (i=0; i<N; i++) {
    sum = sum + b[i];
}
```
- **Problem**: sum is shared so when one thread computes a sum it overwrites the sum of the other threads

- **Solution 1**: #pragma omp critical
	- advantages: locks the computation so only one thread can compute the sum in parallel
	- disadvantages: parallelization has no use

- **Solution 2**: #pragma omp atomic
	- advantages: hardware lock of the operation
	- disadvantages: parallelization is not totally usefull

- **Solution 2**: reduction
	- advantages: every thread has own copy of sum which ist summed at the and when + is parameter of reduction
	- disadvantages: only for some operators possible
```c
sum = 0; 
#pragma omp parallel for reduction(+:sum)
for (int i=0; i<N; i++) {
    sum += b[i];
}
```

---
### Snippet 6

```c
#pragma omp parallel
#pragma omp for
for (i=0; i<N; i++) {
    #pragma omp for
    for (j=0; j<N; j++) {
        a[i][j] = b[i][j];
    }
}
```
- **Problem**: the inner loop is devided to the threads two times, j is shared if its declared outside the loops

- **Solution 1**: only divide outter loop (good parallelization if N is big)
```c
#pragma omp parallel for
for (int i=0; i<N; i++) {
    for (int j=0; j<N; j++) {
        a[i][j] = b[i][j];
    }
}
```

- **Solution 2**: collapse for loops: flattens the two loops into one which can be parallelized
```c
#pragma omp parallel for collapse(2)
for (int i=0; i<N; i++) {
    for (int j=0; j<N; j++) {
        a[i][j] = b[i][j];
    }
}
````

---
Disclamer: the solution finding was supported by Gemini 3.8 flash