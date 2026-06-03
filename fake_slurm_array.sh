#!/bin/bash

export SLURM_ARRAY_JOB_ID=$(date +%s)  # Use current timestamp as a unique job ID for testing
export SLURM_ARRAY_TASK_COUNT=5

SLURM_ARRAY_TASK_ID=0 python array_worker.py "./data"
SLURM_ARRAY_TASK_ID=1 python array_worker.py "./data"
SLURM_ARRAY_TASK_ID=2 python array_worker.py "./data"
SLURM_ARRAY_TASK_ID=3 python array_worker.py "./data"
SLURM_ARRAY_TASK_ID=4 python array_worker.py "./data"

python array_worker.py "./data"