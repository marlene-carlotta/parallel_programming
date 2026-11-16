#!/bin/bash

#SBATCH --partition=lva
#SBATCH --job-name=pi_benchmark
#SBATCH --output=benchmark_results.log
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=12
#SBATCH --exclusive
#SBATCH --time=00:30:00

module purge
module load gcc/12.2.0-gcc-8.5.0-p4pe45v

CSV_FILE="results_recution.csv"

echo "program,threads,pi,time_seconds" > $CSV_FILE

# echo "start serial"
# output=$(srun ./serial)
# pi_val=$(echo "$output" | grep "Approximate value of pi:" | awk '{print $5}')
# time_val=$(echo "$output" | grep "time:" | awk '{print $2}')
# echo "serial,1,$pi_val,$time_val" >> $CSV_FILE

for app in reduction
do
    echo "start $app"
    for threads in 8 12
    do
        export OMP_NUM_THREADS=$threads
        
        output=$(srun --cpus-per-task=$threads ./$app)
        
        pi_val=$(echo "$output" | grep "Approximate value of pi:" | awk '{print $5}')
        time_val=$(echo "$output" | grep "time:" | awk '{print $2}')
        
        echo "$app,$threads,$pi_val,$time_val" >> $CSV_FILE
        
        echo "  -> $app ($threads Threads) | Pi: $pi_val | Zeit: $time_val s"
    done
done

echo "benchmark finished"