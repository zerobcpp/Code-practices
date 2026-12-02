def convert_list(arr, toInt = False):
    N = len(arr)
    for i in range(N):
        if toInt:
            arr[i] = [int(j) for j in inputs[i]]
        else:
            arr[i] = list(arr[i])
    return arr

def d8(x, y):
    cords = []
    for i in range(-1, 2):
        for j in range(-1, 2):
            if i or j:
                cords.append((x+i, y+j))
    return cords

d4 = [0, -1, 0, 1, 0]
dr = {
    0: [0, -1], #<
    1: [-1, 0], #^
    2: [0, 1],  #>
    3: [1, 0],  #v
}

from collections import defaultdict
c = defaultdict(int)

with open('d1t.txt', 'r+') as f:
    inputs = f.read()


inputs = [int(i) for i in inputs.split('\n')]


for i in inputs:
    c[i] += 1

pairs = sorted([(v, i) for i, v in c.items()], key = lambda x:x[0], reverse = True)
p1 = 1
for i in range(3):
    p1 *= pairs[i][1]

print(p1)
    