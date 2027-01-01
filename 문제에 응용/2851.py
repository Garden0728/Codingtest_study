import sys
input = sys.stdin.readline
def solve():
    #100 넘치기 직전까지와 100 넘치고 난후 바로 다음이랑 했을떄 차이를 서로 비교하면 될듯
    best_score = 0
    before_score = 0
    after_score = 0
    score = 0
    arr = [int(input()) for _ in range(10)]
    for i in range(len(arr)):
        score += arr[i]
        if score < 100:
            before_score = score
        elif score > 100:
            after_score = score
            break
        else:
            best_score = 100
    if after_score > 100:
        if best_score == 0 and 100 - before_score < after_score - 100:
            best_score = before_score
        elif best_score == 0 and 100 - before_score > after_score - 100:
            best_score = after_score
        elif best_score == 0 and 100 - before_score ==  after_score - 100:
            best_score = max(before_score, after_score)
    else:
        if score == 100:
            best_score = 100
        else:
            best_score = before_score
    print(best_score)

solve()
