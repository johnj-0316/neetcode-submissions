import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = list(map(lambda x: (((x[1][0] ** 2) + (x[1][1] ** 2)) ** 0.5, x[0]), enumerate(points)))

        heapq.heapify(distances)
        res = []

        while k:
            k -= 1
            res.append(heapq.heappop(distances))
        print(res)
        for i, j in enumerate(res):
            res[i] = points[j[1]]

        return res
