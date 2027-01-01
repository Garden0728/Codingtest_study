import sys
input = sys.stdin.readline

def solve():
    n = int(input())
    arr = list(map(int,input().split()))
    arr.sort()
    mid = (len(arr)-1) // 2
    print(arr[mid])

solve()