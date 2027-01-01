import sys
input = sys.stdin.readline

def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    mid = 0
    for i in range(n):
        mid += arr[i]
    mid = mid / n
    print(mid)

solve()
