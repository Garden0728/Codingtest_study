import sys
import math
input = sys.stdin.readline

def solve():
    arr = []
    best_gap = float('inf')
    for _ in range(4):
        arr.append(list(map(int,input().split())))
    for i in range(1,4):
        for j in range(1,4):
            for k in range(1,4):
                if i == k or j == k or j == i:
                    continue
                gap = math.dist(arr[0],arr[i])
                gap2 = math.dist(arr[i],arr[j])
                gap3 = math.dist(arr[j],arr[k])
                total = gap + gap2 + gap3
                if total < best_gap :
                    best_gap = total

    print(int(best_gap))

solve()
