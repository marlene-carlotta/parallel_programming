#!/bin/bash
#SBATCH --partition=lva
#SBATCH --job-name=code_samples
#SBATCH --output=code_samples.log
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=12
#SBATCH --exclusive
#SBATCH --time=00:30:00

module purge
module load gcc/12.2.0-gcc-8.5.0-p4pe45v

echo -e " ======== With 1 thread ======== \n"
export OMP_NUM_THREADS=1
srun -c 1 ./code 10000000

echo -e " ======== With 4 thread ======== \n"
export OMP_NUM_THREADS=4
srun -c 4 ./code 10000000

echo -e " ======== With 8 thread ======== \n"
export OMP_NUM_THREADS=8
srun -c 8 ./code 10000000

echo -e " ======== With 12 threads ======== \n"
export OMP_NUM_THREADS=12
srun -c 12 ./code 10000000