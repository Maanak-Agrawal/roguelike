# tyler is autistic so he wanted to know how much faster it is do get random number 1-2 vs 1-100
import time, random


s = time.perf_counter()
print(random.randint(1, 2))
e = time.perf_counter() - s
print(e)

s = time.perf_counter()
print(random.randint(1, 100))
f = time.perf_counter() - s
print(str(f) + '\n\n\n')

print(e - f)

