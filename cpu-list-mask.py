#!/usr/bin/env python3
"""Convert Linux CPU ranges into hexadecimal taskset affinity masks"""
import sys
import re

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 cpu-list-mask.py CPU_LIST")
    print(__doc__)
    print('Pass comma-separated zero-based IDs or inclusive ranges. The tool prints a mask without changing any process.')
    print('Example: python3 cpu-list-mask.py 0-3,8,10')
    sys.exit(0)

mask = 0
for field in sys.argv[1].split(','):
    if not re.fullmatch(r'\d+(-\d+)?',field):
        sys.exit('Expected a CPU number or range')
    ends = list(map(int,field.split('-')))
    a,b = ends[0],ends[-1]
    if not 0 <= a <= b <= 65535:
        sys.exit('Expected increasing CPU IDs through 65535')
    mask |= ((1 << (b-a+1))-1) << a
print(hex(mask))
