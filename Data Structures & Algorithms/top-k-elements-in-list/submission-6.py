class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for num in nums:
            if num in counts:
                counts[num] = counts[num] + 1
            else:
                counts[num] = 1
        values = []
        for key, value in counts.items():
            values.append((key, value))
        values = sorted(values, key=lambda item: item[1], reverse = True)
        
        res = []
        for i in range(k):
            res.append(values[i][0])
        return res

        