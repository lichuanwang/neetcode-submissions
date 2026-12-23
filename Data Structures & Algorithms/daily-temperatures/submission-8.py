class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        tracker = []
        for i in range(len(temperatures)):
            while tracker and tracker[-1][1] < temperatures[i]:
                temp = tracker.pop()
                res[temp[0]] = i - temp[0]
            tracker.append((i, temperatures[i]))
        return res


            
            
            
        
        