from collections import Counter
import numpy as np
import math
lines = np.loadtxt("dec_1.txt", dtype=int)
ctr = Counter(lines.tolist())
common = ctr.most_common(3)
print(math.prod([k[0] for k in common]))