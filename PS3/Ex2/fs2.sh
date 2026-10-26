#!/bin/bash

#SBATCH --partition=lva
#SBATCH --job-name fs2
#SBATCH --output=fs2.log
#SBATCH --exclusive

module purge 
module load gcc/12.2.0-gcc-8.5.0-p4pe45v

echo "false sharing 2 with 1 processor"

OMP_NUM_THREADS=6 GOMP_CPU_AFFINITY=0,1,2,3,4,5 srun perf stat -e LLC-load-misses -e LLC-store-misses -e L1-dcache-load-misses -e L1-dcache-store-misses ./false_sharing_2 100000000

echo "false sharing 2 with 2 processors"

OMP_NUM_THREADS=6 GOMP_CPU_AFFINITY=0,1,2,6,7,8 srun perf stat -e LLC-load-misses -e LLC-store-misses -e L1-dcache-load-misses -e L1-dcache-store-misses ./false_sharing_2 100000000