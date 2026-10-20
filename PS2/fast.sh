#!/bin/bash

#SBATCH --partition=lva
#SBATCH --job-name fast
#SBATCH --output=output_fast.log
#SBATCH --exclusive

OMP_NUM_THREADS=1 srun ./fast

