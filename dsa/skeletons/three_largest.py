nums = [1,2,3,4,3,2,3,2,35,6,7,99,155]

from heapq import heappop, heappush, heapify

def get_three_largest(nums):
    a = nums[0:3]
    heapify(a)

    for i in range(3,len(nums)):
        heappush(a, nums[i])
        heappop(a)
    
    return a


print(get_three_largest(nums))