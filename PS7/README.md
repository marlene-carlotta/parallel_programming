# Parallel programing – Proseminar 7
---

## Exercise 1

### Consider the following individual code snippets, and analyze them regarding dependencies.

```c
for (int i=0; i < n-1; i++) {
    x[i] = (y[i] + x[i+1]) / 7;
}
```

- x[i+1] has to be read before another thread writes to it
- write after read dependency
- Soltuion: create e new x array

```c
typeof(x[0]) *x_new = malloc(n * sizeof(*x));

#pragma omp parallel for
for (int i=0; i < n-1; i++) {
    x[i] = (y[i] + x[i+1]) / 7;
}

#pragma omp parallel for
for (int j=0; j < n-1; j++){
	x[j] = x_new[j];
}

free(x_new);
```

---

```c
for (int i=0; i < n; i++) {
    a = (x[i] + y[i]) / (i+1);
    z[i] = a;
}

f = sqrt(a + k);
```

- Problem: sequential code would have a from the last iteration, with different threads this is not given
- Solution: use lastprivate(a)

```c
#pragma omp parallel for lastprivate(a)
for (int i=0; i < n; i++) {
    a = (x[i] + y[i]) / (i+1);
    z[i] = a;
}

f = sqrt(a + k);
```

---

```c
for (int i=0; i < n; i++) {
   x[i] = y[i] * 2 + b * i;
}


for (int i=0; i < n; i++) {
   y[i] = x[i]  + a / (i+1);
}
```

- Problem: second loop needs x[i] from the first loop 
- Solution: one loop

```c
#pragma omp parallel for
for (int i=0; i < n; i++) {
   x[i] = y[i] * 2 + b * i;
   y[i] = x[i]  + a / (i+1);
}
```

---

## Exercise 2

### In this exercise we try to parallelize loops which have data dependencies. Look at the following individual code snippets.

- see code.c

```c
 ======== With 1 thread ======== 
Code snippet a: 0.054587 seconds
Code snippet a with omp: 0.048419 seconds
Code snippet b: 0.079586 seconds
Code snippet b with omp: 0.087482 seconds
Code snippet c: 0.063975 seconds
Code snippet c with omp: 0.041682 seconds

 ======== With 4 thread ======== 
Code snippet a: 0.054331 seconds
Code snippet a with omp: 0.013021 seconds
Code snippet b: 0.079752 seconds
Code snippet b with omp: 0.023067 seconds
Code snippet c: 0.064236 seconds
Code snippet c with omp: 0.011059 seconds

 ======== With 8 thread ======== 
Code snippet a: 0.054272 seconds
Code snippet a with omp: 0.015221 seconds
Code snippet b: 0.080804 seconds
Code snippet b with omp: 0.014890 seconds
Code snippet c: 0.064887 seconds
Code snippet c with omp: 0.006964 seconds

 ======== With 12 threads ======== 
Code snippet a: 0.054388 seconds
Code snippet a with omp: 0.006515 seconds
Code snippet b: 0.080529 seconds
Code snippet b with omp: 0.012321 seconds
Code snippet c: 0.064926 seconds
Code snippet c with omp: 0.005988 seconds
```

<p align="center">
  <img src="benchmark_plots.png" width="800">
  <br>
  <em>Figure 1: Results of code snippets</em>
</p>

---

## Exercise 3

```c
for (int i = 0; i < 4; ++i) {
    for (int j = 1; j < 4; ++j) {
        a[i + 2][j - 1] = b * a[i][j] + 4;
    }
}
```

### For each iteration, give the corresponding distance and direction vectors

- distance vector: d = (2 -1)
- directions: (<,>)

<p align="center">
  <img src="distance_direction.JPG" width="600">
  <br>
  <em>Figure 2: Computation of distance and direction</em>
</p>

<p align="center">
  <img src="loops.JPG" width="600">
  <br>
  <em>Figure 3: Hand iteration through loops</em>
</p>

### What type of dependence is represented in this code snippet?

- Read after Write
- see iteration i=0, j=2 write to a[2][1]
- see iteration i=2, j=1 read from a[2][1]

### How would you parallelize this code?

- dependency between i=0/i=2 and i=1/i=3
- no dependency i=0/i=1 and i=2/i=3
- ->two loops

```c
#pragma omp parallel
{
    #pragma omp for collapse(2)
    for (int i = 0; i < 2; ++i) {
        for (int j = 1; j < 4; ++j) {
            a[i + 2][j - 1] = b * a[i][j] + 4;
        }
    }
    #pragma omp for collapse(2)
    for (int i = 2; i < 4; ++i) {
        for (int j = 1; j < 4; ++j) {
            a[i + 2][j - 1] = b * a[i][j] + 4;
        }
    }
}
```