import sys
input = sys.stdin.readline

def solve():
    n = int(input())
    arr = []
    ctn = 0
    for i in range(n):
        arr.append(list(map(int, input().split())))
    for i in range(111,999):
        check = False
        ex = str(i)
        if "0" in ex or ex[0] == ex[1] or ex[1] == ex[2] or ex[2] == ex[0]:
            continue

        for j in range(0,n):
            strike = 0
            ball = 0
            for k in range(0, len(str(arr[j][0]))):
                ex2 = str(arr[j][0])
                if ex2[k] in ex:
                    index = ex.find(ex2[k])
                    if k == index:
                        strike += 1
                    else:
                        ball += 1
            if strike == arr[j][1] and ball == arr[j][2]:
                check = True
            else:
                check = False
                break
        if check:
            ctn += 1

    print(ctn)



solve()