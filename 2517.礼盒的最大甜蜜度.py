#
# @lc app=leetcode.cn id=2517 lang=python3
#
# [2517] 礼盒的最大甜蜜度
#

from bisect import bisect_left

# @lc code=start


class Solution:
    def maximumTastiness(self, price: List[int], k: int) -> int:
        price.sort()
        # 判断给定一个d的时候，能不能满足选k个
        def check(d) -> bool:
            d += 1
            cnt = 1
            pre = price[0]
            for p in price[1:]:
                if p-pre >= d:
                    cnt += 1
                    pre = p

            return cnt < k

        
        # 设定搜索范围，给定k和设定差值（甜蜜度）的时候，能不能达到k
        ran = (price[-1]-price[0]) // (k-1)
        return bisect_left(range(ran+1), True, key=check)


# @lc code=end
