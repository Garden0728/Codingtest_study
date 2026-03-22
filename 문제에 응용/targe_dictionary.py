def two_sum(nums,target):
    memo = {}
    for v in nums:
        memo[v] = 1
    for v in nums:

        if target - v in memo:
            return True
    return False

###같은 원소를 두번 쓰면 안된다는 조건을 확인하고 Dictionary와 튜플을 사용.

def two_sum2(nums,target):
    memo = {}
    for i,v in enumerate(nums):
        memo[v] = i
    for i in range(len(nums)):
        need = target - nums[i]
        if need in memo:
            if memo[need] != i:
                return True
    return False

def two_sum3(nums,target):
    memo = {}
    for i,v in enumerate(nums):
        need = target - v
        if need in memo:
            return True
        memo[v] = i
    return False



two_sum3(nums=[4,1,9,7,8,2],target=14)


