import os
import tempfile
from contextlib import contextmanager

slurm_array_job_id = os.getenv("SLURM_ARRAY_JOB_ID", "0")
slurm_array_task_id = int(os.getenv("SLURM_ARRAY_TASK_ID", "0"))
slurm_array_task_count = int(os.getenv("SLURM_ARRAY_TASK_COUNT", "1"))

output_context = os.path.join(tempfile.gettempdir(), f"slurm_{slurm_array_job_id}_{slurm_array_task_id}.out")
map_context = os.path.join(tempfile.gettempdir(), f"slurm_{slurm_array_job_id}_{slurm_array_task_id}.map")

class SlurmUtils:

    @staticmethod
    def chunks(xs: list, n: int):
        n = max(1, n)
        return (xs[i:i+n] for i in range(0, len(xs), n))

    @staticmethod
    @contextmanager
    def Chunk( files: list ):
        chunk = list(SlurmUtils.chunks( files, slurm_array_task_count ))[slurm_array_task_id]
        try:
            yield chunk
        finally:
            pass

    @staticmethod
    @contextmanager
    def Context():
        file = None
        try:
            file = open(output_context, "a+")
            print( f"Using {output_context} as our scratchpad" )
            yield file
        finally:
            if file:
                file.close()

Chunk = SlurmUtils.Chunk
Context = SlurmUtils.Context