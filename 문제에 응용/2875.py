import sys

input = sys.stdin.readline


def solve():
    arr  = list(map(int, input().split()))
    total = (arr[0]+ arr[1]) - arr[2]

    count = 0
    k =0
    for i in range(2,total,2):
        k+=1
        if i <= arr[0] and k <= arr[1] and i + k <= total:
            count += 1
        else:
            break


    print(count)




solve()