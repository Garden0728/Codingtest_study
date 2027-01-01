import sys
input = sys.stdin.readline


def solve():
    arr = list(map(int, input().split()))
    arr.sort() #오름 차순 정렬
    #최소값
    value = arr[0]
    i = 0
    count = 0
    while True:
        if value % arr[i] == 0:
            count = count + 1
        if count >= 3:
            break
        else :
            if i == len(arr) - 1:
                i = 0
                count = 0
                value = value + 1
            i = i+1

    print(value)



solve()