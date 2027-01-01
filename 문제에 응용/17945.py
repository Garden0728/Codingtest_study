import sys
input = sys.stdin.readline

def solve():
    a, b = map(int, input().split())
    for i in range(-2000,2001):
        if ((i*i) + (2*a*i) + b) == 0:
            print(i)

solve()