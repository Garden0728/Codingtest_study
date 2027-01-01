import sys
input = sys.stdin.readline

#*
# 남는 사탕은 없어야 한다.
# 남규는 영훈이보다 2개 이상 많은 사탕을 가져야 한다.
# 셋 중 사탕을 0개 받는 사람은 없어야 한다.
# 택희가 받는 사탕의 수는 홀수개가 되어서는 안 된다.
#
# *#
def solve():
    n = int(input())
    count = 0
    for i in range(1,n): #택희
        for  j in range(1,n): #영훈
           for k in range(1,n): #남규
               if i % 2 == 0 and k - j >= 2 and n - (i + k + j)==0:
                   count += 1

    print(count)


solve()