"""foxin: compact text utility for word budget (python)"""
import sys

def run(args: list[str]) -> int:
    print("foxin: word-budget ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
