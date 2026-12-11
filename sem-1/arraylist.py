import sys

a = []

for i in range(70):
    cap = (sys.getsizeof(a) - 56) // 8
    print(len(a), cap)
    a.append(i)