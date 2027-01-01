import sys
input = sys.stdin.readline
#양 먹을 수 있는 양 0번째, 염소 1번쨰 n 양과 염소 전체수 2 먹이 총량 3
def solve():
    arr = list(map(int, input().split()))
    i = 1
    j = 1
    a = 0 #양 수
    b = 0 # 염소 수
    ctn = 0
    while arr[0] * i <= arr[3] and i <= 1000 :
        j = 1
        while j * arr[1] + arr[0] * i <= arr[3] and j <= 1000:
            if arr[3] - arr[0] * i == j * arr[1] and arr[2] == i + j:
                ctn += 1
                a = i
                b = j
            j+=1
        i+=1
    if ctn == 1:
        print(a,b)
    else:
        print(-1)






solve()
