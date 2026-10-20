#!/bin/bash

#SBATCH --partition=lva
#SBATCH --job-name slow
#SBATCH --output=output_slow.log
#SBATCH --exclusive

OMP_NUM_THREADS=12 srun -c 12 ./slow

