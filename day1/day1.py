import numpy as np
from collections import Counter
import math

with open('day1_data.txt', 'r') as fd:
    lines = fd.read().split()
    num = [int(x) for x in lines]
three_comm = Counter(num).most_common(3)
three_ele = [number for number, count in three_comm]
r = math.prod(three_ele)

print(r)
counts = Counter(num)
least_common = sorted(counts.items(), key = lambda item: item[1])[:3]
val = [numb for numb, _ in least_common]
least = math.prod(val)
print(least)