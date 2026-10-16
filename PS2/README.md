# Parallel Programming – Proseminar 2
---

## Exercise 1

### Create a table and figures that illustrate the measured data and study them. What effects can you observe?

<p align="center">
  <img src="Figure_NoFlag.png" alt="Comparison of slow.c medium. fast.c on multiple cores" width="800">
  <br>
  <em>Figure 1: Comparison of slow.c, medium.c, and fast.c execution times across multiple cores.</em>
</p>

<p align="center">
  <img src="Table_NoFlag.png" alt="Comparison of slow.c medium. fast.c on multiple cores" width="800">
  <br>
  <em>Table 1: Comparison of slow.c, medium.c, and fast.c execution times across multiple cores.</em>
</p>

Observable:
- slow programm increases (up top 6 seconds) until 4 cores then decreases bei 3/4 and stagnates
- medium programm increases constantly with a small jump between 4 and 5 cores (smaller increase than slow programm ending at 2 seconds)
- fast programm decreases from 0.05 seconds until 0.014 seconds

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
- not much variance the data to beginn with if faster

