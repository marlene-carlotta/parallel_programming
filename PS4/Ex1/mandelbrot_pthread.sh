#!/bin/bash

#SBATCH --partition=lva
#SBATCH --job-name=mandelbrot
#SBATCH --output=mandelbrot.log
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=12
#SBATCH --exclusive

module purge
module load gcc/12.2.0-gcc-8.5.0-p4pe45v

srun -c 12 --cpu-bind=cores,verbose time ./mandelbrot_pthread