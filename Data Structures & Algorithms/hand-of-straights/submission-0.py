class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if groupSize > len(hand) or (len(hand) % groupSize != 0): return False
        handMap = {}
        for h in hand:
            if h in handMap:
                handMap[h] += 1
            else:
                handMap[h] = 1
        while handMap:
            currMin = float("inf")
            for k, v in handMap.items():
                currMin = min(currMin, k)
            handMap[currMin] -= 1
            if handMap[currMin] == 0:
                handMap.pop(currMin)
            for i in range(1, groupSize):
                if (currMin + i) not in handMap:
                    return False
                handMap[currMin + i] -= 1
                if handMap[currMin + i] == 0:
                    handMap.pop(currMin + i)
        return True
        # 2:1 3:1 4:1 5:1
        # currmin = 2
        # 
        
            

        