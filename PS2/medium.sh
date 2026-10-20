#!/bin/bash

#SBATCH --partition=lva
#SBATCH --job-name medium
#SBATCH --output=output_medium.log
#SBATCH --exclusive

OMP_NUM_THREADS=12 srun -c 12 ./medium

