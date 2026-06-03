#!/bin/bash
#SBATCH --job-name=slurm_array
#SBATCH --output=log/slurm_array_%A_%a.out
#SBATCH --error=log/slurm_array_%A_%a.err
#SBATCH --array=1-5

srun python3 array_worker.py "./data"

python3 array_worker.py "./data"