#!/bin/bash

#SBATCH --partition=lva
#SBATCH --job-name=hadamard
#SBATCH --output=hadamard.log
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --exclusive

module purge
module load gcc/12.2.0-gcc-8.5.0-p4pe45v

srun time perf stat -e LLC-load-misses -e LLC-store-misses ./hadamard_1 2000
srun time perf stat -e LLC-load-misses -e LLC-store-misses ./hadamard_2 2000