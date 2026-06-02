#!/bin/env python

from argparse import ArgumentParser
from glob import glob
from slurm_utils import Chunk, Context

if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("data_dir", help="Directory containing data files to process")
    args = parser.parse_args()

    data_files = glob(f"{args.data_dir}/*")

    with Context() as context:
        with Chunk( data_files ) as chunk:
            for file in chunk:
                print(f"Processing {file} in task {chunk}")
                context.write(f"Processed {file}\n")