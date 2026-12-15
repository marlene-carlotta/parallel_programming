#!/bin/bash

#SBATCH --partition=lva
#SBATCH --job-name=vector_man
#SBATCH --output=vector_man.log
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --exclusive
#SBATCH --time=00:10:00

module purge
module load gcc/12.2.0-gcc-8.5.0-p4pe45v
export OMP_NUM_THREADS=1

CSV_FILE="results__man.csv"

echo "size,time_seconds" > $CSV_FILE

for size in 1000 10000 100000 2048
do
    output=$(srun ./vector_man $size)
    
    time_val=$(echo "$output" | grep "time:" | awk '{print $2}')
	verification_val=$(echo "$output" | grep "verification:" | awk '{print $2}')
    
    echo "$size,$time_val" >> $CSV_FILE
    
    echo "  -> Size: $size | Time: $time_val s | Verification: $verification_val"
done

echo "benchmark finished"