import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = list(map(lambda x: -x, stones))
        heapq.heapify(stones)
        
        while len(stones) > 1:
            stone_1 = heapq.heappop(stones)
            stone_2 = heapq.heappop(stones)

            largest = stone_1 if stone_1 < stone_2 else stone_2
            new_stone_1 = largest - stone_1
            new_stone_2 = largest - stone_2

            if new_stone_1:
                heapq.heappush(stones, new_stone_1)

            if new_stone_2:
                heapq.heappush(stones, new_stone_2)

        return stones[0] * -1 if stones else 0
