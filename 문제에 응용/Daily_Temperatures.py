#매일의 온도를 나타내는 int형 배열 temperatures가 주어진다.
#answer배열 원소 answer[i]는 i번 째 날의 온도보다 더 따듯해지기까지 며칠을
#기다려야하는지 나타낸다. 만약 더 따듯해지는 날이 없다면 answer[i] == 0이다.
#answer 배열을 반환하는 함수를 구하시오.
#제약조건 : 1<temperatures.len <= 10^5 시간 복잡도에 영향있움 n^2 안됌 nlogn,
#30 <= temperatures[i]<=100

##튜플 이용해서 stack으로 O(n)으로 구현
class Daily_Temperatures(object):
    def dailytemperatures(self,temperatures):
        stack = []
        ans = [0 for i in range(len(temperatures))]
        for c,temperatures in enumerate(temperatures):
            while stack and stack[-1][1] < temperatures:
                prev_d,_ = stack.pop()
                ans[prev_d] = c - prev_d
            stack.append((c,temperatures))
        return ans

Daily_Temperatures = Daily_Temperatures()
Daily_Temperatures.dailytemperatures([73,56,77,87,44,66,55,44,77])





