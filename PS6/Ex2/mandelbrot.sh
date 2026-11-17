#!/bin/bash

#SBATCH --partition=lva
#SBATCH --job-name=mandelbrot_omp
#SBATCH --output=mandelbrot_omp.log
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=12
#SBATCH --exclusive
#SBATCH --time=00:30:00

module purge
module load gcc/12.2.0-gcc-8.5.0-p4pe45v

CSV_FILE="results_mandelbrot_omp_static.csv"

echo "scheduler,threads,time_seconds" > $CSV_FILE


for scheduler in static dynamic guided auto
do
	export OMP_SCHEDULE="$scheduler"
    for threads in 1 4 8 12
    do
        export OMP_NUM_THREADS=$threads
        
        output=$(srun --cpus-per-task=$threads ./mandelbrot_openmp)
        
        time_val=$(echo "$output" | grep "time:" | awk '{print $2}')
        
        echo "$scheduler,$threads,$time_val" >> $CSV_FILE
        
        echo "  -> $scheduler ($threads Threads) | Zeit: $time_val s"
    done
done

echo "benchmark finished"