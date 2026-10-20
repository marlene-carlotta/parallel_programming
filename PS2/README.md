# Parallel programing – Proseminar 2
---

## Exercise 1

### Create a table and figures that illustrate the measured data and study them. What effects can you observe?

<p align="center">
  <img src="Figure_NoFlags.png" alt="Comparison of slow.c medium. fast.c on multiple cores" width="800">
  <br>
  <em>Figure 1: Comparison of slow.c, medium.c, and fast.c execution times across multiple cores.</em>
</p>

<p align="center">
  <img src="Table_NoFlag.png" alt="Comparison of slow.c medium. fast.c on multiple cores" width="800">
  <br>
  <em>Table 1: Comparison of slow.c, medium.c, and fast.c execution times across multiple cores.</em>
</p>

Observable:
- slow program increases (up top 6 seconds) until 4 cores then decreases bei 3/4 and stagnates
- medium program increases constantly with a small jump between 4 and 5 cores (smaller increase than slow program ending at 2 seconds)
- fast program decreases from 0.05 seconds until 0.014 seconds

Noticeable:
- increase core 1-4 for slow:
- works with "critical" so every process has to wait until the other one is ready to start
- the more cores the more overhead for handover?
- decrease at 5 cores for slow:
- reason is 4 physical cores and 4 logical cores but why?
- maybe when all the physical cores spam for unlock question it is more computaional workload than when the logical cores join because the ones in the same core are stealing computaional power from each other so less unlock questions? (gemini)


- constant increase of medium:
- the work is distrbuted but a specific storage space can only be accessed to one at a time
- why increase? -> more locking and unlocking overhead of the storage space with more cores


- small decrease for fast (very fast from the beginning):
- work is distributed to the cores and reassembled later
- results in more cores = faster

### See if you can reduce the execution times even further by trying out different compiler flags (optimization flags).

- Of2: speed optimization: code reordering, loop unrolling...
- Ofast: fast math, rearranging/simplifying expressions 
### How stable are the measurements when running the experiments multiple times?

<p align="center">
  <img src="Figure_FlagComparision.png" alt="Comparison for different compiler flags" width="800">
  <br>
  <em>Figure 1: Comparison with different compiler flags.</em>
</p>

<p align="center">
  <img src="Table_FlagComparision.png" alt="Comparison for different compiler flags" width="800">
  <br>
  <em>Table 1: Comparison with different compiler flags.</em>
</p>

- the faster the more stable
- not much variance in data to beginn with if faster


---

## Exercise 2

### How is the speedup of a parallel program defined?

- ratio of t<sub>s</sub> (time the best sequential algorithm needs on one processor) to t<sub>p</sub> (time a parallel algorithm executed on p processors needs): S(p) := t<sub>s</sub>/t<sub>p</sub>

### What is the formal definition of Amdahl's law and what relationship does it describe for parallel programs (explain in your own words)? Why/How is this significant?

- Amdahl's law = $$S = \frac{1}{f + \frac{1 - f}{p}}$$
- $f$: serial part of program, $p$ processors the program is executed on
- speedup of a paralleliziable program is limited by the part of the program that has to be serial
- siginficant to clarify: How much of a speed boost can we expect? Is it worth the effort?

### Compute the theoretical speedup of a program that spends 10% of its time in unparallelizable, sequential regions for 6 cores and for a hypothetically unlimited number of cores.

$$
S(6) = \frac{1}{0.1 + \frac{0.9}{6}} = \frac{1}{0.25} = 4
$$

$$
\lim_{p \to \infty} S(p) = \frac{1}{f} = \frac{1}{0.1} = 10
$$

### Compute the theoretical speedup of a program that spends 20\% of its time in unparallelizable, sequential regions for 6 cores and for a hypothetically unlimited number of cores.

$$
S(6) = \frac{1}{0.2 + \frac{0.8}{6}} = \frac{1}{\frac{1}{3}} = 3
$$

$$
\lim_{p \to \infty} S(p) = \frac{1}{f} = \frac{1}{0.2} = 5
$$

- interesting: anti proportional for infinite cores

### Given an algorithm of time complexity O(n^3). How large (in %) can the unparallelizable, sequential region be at most, such that a speedup of 10 can be achieved using 64 cores?

$$
S(p) = \frac{1}{f + \frac{1 - f}{p}}
$$

$$
10 = \frac{1}{f + \frac{1 - f}{64}}
$$

$$
\frac{1}{10} = f + \frac{1 - f}{64}
$$

$$
0{,}1 = f + \frac{1 - f}{64}
$$

$$
0{,}1 = f + \frac{1}{64} - \frac{f}{64}
$$

$$
0{,}1 = \frac{63}{64}f + \frac{1}{64}
$$

$$
0{,}1 - \frac{1}{64} = \frac{63}{64}f
$$

$$
\frac{6{,}4}{64} - \frac{1}{64} = \frac{63}{64}f
$$

$$
\frac{5{,}4}{64} = \frac{63}{64}f
$$

$$
5{,}4 = 63f
$$

$$
\frac{5{,}4}{63} = f
$$

$$
0{,}08571 \approx f
$$

$$
8{,}57\,\% \approx f
$$

- amdahl's law doesn't take time complexity into account, sequential part is given as a percentage