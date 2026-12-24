class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if groupSize > len(hand) or (len(hand) % groupSize != 0): return False
        handMap = {}
        for h in hand:
            if h in handMap:
                handMap[h] += 1
            else:
                handMap[h] = 1
        minH = list(handMap.keys())
        heapq.heapify(minH)
        while minH:
            first = minH[0]
            for i in range(first, first + groupSize):
                if i not in handMap:
                    return False
                handMap[i] -= 1
                if handMap[i] == 0:
                    if i != minH[0]:
                        return False
                    heapq.heappop(minH)
        return True
        
            

        