#!/usr/bin/env python3
"""Convert Linux CPU ranges into hexadecimal taskset affinity masks"""
import sys
import re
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
