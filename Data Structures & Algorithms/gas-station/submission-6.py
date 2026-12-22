class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1

        cur = 0
        res = 0
        for i in range(len(cost)):
            cur += gas[i]
            if cost[i] > cur:
                res = i+1
                cur = 0
            else:
                cur -= cost[i]
            
        return res