#
# @lc app=leetcode.cn id=275 lang=python3
#
# [275] H 指数 II
#
from bisect import bisect_left
# @lc code=start


class Solution:
    def hIndex(self, citations: List[int]) -> int:
        n = len(citations)
        h = 0

        # 解(1)  时间复杂度：O(n) = nlog(n)

        # # h最小值是0，最多是n
        # for h_index in range(0, n+1):
        #     left = bisect_left(citations, h_index)
        #     # 被引次数不小于 h 的篇数
        #     if n-left >= h_index:
        #         h = h_index
        #

        # 解(2) 时间复杂度：O(n)
        # 倒着找最快
        # for i, h in enumerate(citations):
        #     if h >= n - i:
        #         # 返回需要注意 h不是连续的数
        #         return n-i
        # # 枚举没有的话返回0
        # return 0

        # 解(3) 二分法 citation已经排序
        left, right = 0, n + 1   # 左闭右开 [0, n+1)

        while left < right:
            mid = (left + right) // 2
            if citations[ - mid] >= mid:       # true 在左侧，往右扩
                left = mid + 1
            else:
                right = mid
        
        return left - 1


# @lc code=end
