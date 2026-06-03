import sys

class Log():
    def __init__(self, verbosity=0):
        self.verbosity = verbosity
    
    def log(self, message):
        if self.verbosity > 0:
            print(f"[II]\t{message}")
    
    def debug(self, message):
        if self.verbosity > 1:
            print(f"[DD]\t{message}", flush=True)
    
    def warn(self, message):
        if self.verbosity > 0:
            print(f"[WW]\t{message}", file=sys.stderr, flush=True)

    def error(self, message):
        print(f"[EE]\t{message}", file=sys.stderr, flush=True)