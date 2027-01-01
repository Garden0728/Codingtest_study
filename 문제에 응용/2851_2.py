import sys
input = sys.stdin.readline

def solve():
    arr = [int(input()) for _ in range(10)]
    score = 0
    before = 0
    for i in range(0,10):
        before = score
        score += arr[i]
        if score >= 100:
            if score != 100:
                if 100 - before < score - 100:
                    print(before)
                elif 100 - before >= score - 100:
                    print(score)
            else:
                print(score)
            break
    if score < 100:
        print(score)

solve()