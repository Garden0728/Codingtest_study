#지붕은 수평 부분과 수직 부분으로 구성되며, 모두 연결되어야 한다.
#지붕의 수평 부분은 반드시 어떤 기둥의 윗면과 닿아야 한다.
#지붕의 수직 부분은 반드시 어떤 기둥의 옆면과 닿아야 한다.
#지붕의 가장자리는 땅에 닿아야 한다.
#비가 올 때 물이 고이지 않도록 지붕의 어떤 부분도 오목하게 들어간 부분이 없어야 한다.


import sys
input = sys.stdin.readline

def solve():
    n = int(input())
    arr = []
    for i in range(n):
        arr.append(list(map(int, input().split())))
    h_max = 0
    for i in range(1,n):
        if h_max < arr[i][0]:
            h_max = arr[i][0]
    print(h_max)


solve()