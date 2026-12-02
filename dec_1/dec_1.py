from collections import Counter
import numpy as np
import math
lines = np.loadtxt("dec_1.txt", dtype=int)
ctr = Counter(lines.tolist())
common = ctr.most_common(3)
least_common = ctr.most_common()[-3:]
print("Common: ", math.prod([k[0] for k in common]))
print("Least Common: ", math.prod([k[0] for k in least_common]))