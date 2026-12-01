class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = defaultdict(int)
        dp[0] = 1
        for num in nums:
            newdp = defaultdict(int)
            for total, count in dp.items():
                newdp[total + num] += count
                newdp[total - num] += count

            dp = newdp

        return dp[target]