import sys
input = sys.stdin.readline

def solve():
    a,b,c,d = map(int,input().split())
    for x in range(0,d+1,a):

        for y in range(x,d+1,b):

            for z in range(y,d+1,c):
               if z == d:
                print(1)
                return
    print(0)

solve()