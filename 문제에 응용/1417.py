import sys
input = sys.stdin.readline

def solve():
    n = int(input())
    arr = [int(input()) for _ in range(n)]
    count = 0
    for i in range(1,n):
        if arr[0] <= arr[i]:
                while arr[0] <= arr[i]:
                    arr[0]+=1
                    big = max(arr[1:])
                    arr[arr.index(big,1)]-=1
                    count += 1
    print(count)
solve()
