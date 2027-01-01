import sys
input = sys.stdin.readline

#3중에서 2중으로 줄인 버전
def solve():
    arr = list(map(int,input().split()))
    for i in range(0,arr[3]+1,arr[0]):
        for j in range(0,(arr[3] - i)+1,arr[1]):
            if (arr[3] - (i+j)) % arr[2] == 0:
                print(1)
                return
    print(0)
solve()