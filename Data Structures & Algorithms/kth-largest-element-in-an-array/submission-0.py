import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        res = []
        nums = list(map(lambda x: -x, nums))
        heapq.heapify(nums)

        while len(res) < k:
            num = heapq.heappop(nums)
            res.append(num)

        return res[-1] * -1

