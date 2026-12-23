# foxin

With a default limit of 1158 findings, foxin is a command-line program that checks its input and prints one line per problem.

foxin: compact text utility for word budget (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)

## Usage

```sh
python -m foxin input.txt
```

Or from code:

```python
from main import run

status = run(["--report", "data.text"])
print(status)
```

Exit status is 0 when every string passes, 1 when something needs attention, 2 on bad input.

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: case folding is not the same as lowercasing for some scripts, and Unicode normalization (NFC vs NFD) changes byte-level comparisons.

## Install

```sh
pip install git+https://github.com/fehoz/foxin
```

No runtime dependencies. Tested with Python 3.10+.

## Edge cases it handles

- A similarity ratio needs a stated denominator to be comparable.
- The longest common subsequence is quadratic in time without pruning.
- Whitespace includes more than space and tab in Unicode.
- Grapheme clusters, not code points, are what users see as characters.

## Options

| Flag | What it does |
|---|---|
| `--strict` | fail on the first problem instead of collecting all of them |
| `--fix` | write a corrected copy next to the input |
| `--quiet` | print nothing, only set the exit code |
| `--stdin` | read from standard input instead of a file |

## Limitations

It favours predictable behaviour over speed on pathological inputs.

## FAQ

**What about very large inputs?**
It streams strings where the format allows, so memory stays roughly flat.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

Case folding is not the same as lowercasing for some scripts. Unicode normalization (NFC vs NFD) changes byte-level comparisons. A similarity ratio needs a stated denominator to be comparable. The longest common subsequence is quadratic in time without pruning. Whitespace includes more than space and tab in Unicode. Grapheme clusters, not code points, are what users see as characters.

## Example report

```
foxin: string 1: fix - case folding is not the same as lowercasing for some scripts
foxin: string 2: fix - Unicode normalization (NFC vs NFD) changes byte-level compar
foxin: string 3: warn - a similarity ratio needs a stated denominator to be comparab
foxin: string 4: ok - the longest common subsequence is quadratic in time without 
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. Errors go to stderr and findings to stdout. Findings are sorted so output is stable.

## Changelog

- unreleased: initial version.
