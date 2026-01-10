#
# @lc app=leetcode.cn id=2439 lang=python3
#
# [2439] 最小化数组中的最大值
#
from bisect import bisect_left
# @lc code=start


class Solution:
    def minimizeArrayValue(self, nums: List[int]) -> int:
        # 提米类似于移动积木块
        def check(flag: int) -> bool:
            extra = 0
            # 循环不到第一个
            for i in range(len(nums)-1, 0, -1):
                # 多出的
                new_num = nums[i] + extra
                extra = max(0, new_num - flag)
            return nums[0]+extra <= flag

        return bisect_left(range(max(nums)), True, lo=min(nums), key=check)
# @lc code=end
