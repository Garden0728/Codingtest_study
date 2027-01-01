import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    count = 0
    for i in range(1,500+1):
        for j in range(i+1,500+1):
            if (j*j)-(i*i) == n:
                count += 1

    print(count)



solve()