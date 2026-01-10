#
# @lc app=leetcode.cn id=2563 lang=python3
#
# [2563] 统计公平数对的数目
#

from bisect import bisect_left, bisect_right


# @lc code=start
class Solution:
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:
        # 转化为二分查找问题：lower - nums[i]< nums[j] <= upper - nums[i]
        nums.sort()
        count = 0
        # for i 查找下标大于i的满足条件的值
        for i in range(len(nums)):
            L = lower - nums[i]
            R = upper - nums[i]
            count += bisect_right(nums, R, i+1) - bisect_left(nums, L, i+1)

        return count

# 时间复杂度 nums.sort()为O(n)，for循环n * bisect log(n)= n log(n) 总共nlog(n)
# @lc code=end
