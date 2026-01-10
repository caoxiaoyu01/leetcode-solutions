#
# @lc app=leetcode.cn id=875 lang=python3
#
# [875] 爱吃香蕉的珂珂
#

from bisect import bisect_left
import math

# @lc code=start


class Solution:

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # 判断某个速度能否在h小时内吃掉所有香蕉
        def check(k) -> bool:
            cnt = 0
            for p in piles:
                cnt += math.ceil(p/k)
            return cnt <= h

        # range 是速度k的范围 [math.ceil(sum(piles)/h),max(piles)]
        low = math.ceil(sum(piles)/h)
        up = max(piles)
        # 注意这里返回的是index
        hour_idx = bisect_left(range(low, up+1), True, key=check)

        return low + hour_idx
    
# 时间复杂度：O(n) p*log(max(piles)) p为len(piles)
# @lc code=end
