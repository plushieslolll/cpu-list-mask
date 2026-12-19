# cpu-list-mask

Convert Linux CPU ranges into hexadecimal taskset affinity masks.

Pass comma-separated zero-based IDs or inclusive ranges. The tool prints a mask without changing any process.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 cpu-list-mask.py 0-3,8,10
```

```text
0x50f
```

## Test

Run `python3 test_cli.py` to check the command line examples.
