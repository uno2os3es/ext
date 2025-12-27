#!/usr/bin/env python
import json

with open('text3.json', 'r') as f:
    j = json.load(f)
    l1 = []
    for k, v in j.items():
        l1.append(k)
    with open('text-based.txt', 'w') as fo:
        for x in l1:
            fo.write(str(x))
            fo.write('\n')

print('done')
