import sys
input = sys.stdin.readline

def solve():
    arr = [int(input()) for _ in range(9)]
    arr.sort()
    max = sum(arr)
    for i in range(9):
        for j in range(i+1, 9):
            if max - (arr[i] + arr[j]) == 100:
                for k in range(9):
                    if(k != i and k != j):
                        print(arr[k])
                return


solve()