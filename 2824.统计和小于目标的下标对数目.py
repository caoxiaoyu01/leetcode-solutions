#
# @lc app=leetcode.cn id=2824 lang=python
#
# [2824] 统计和小于目标的下标对数目

# 解：
# 只看数目，所以可以排序使用双指针
# 时间复杂度：O(nlogn) 排序
# 空间复杂度：O(logn) 排序

# @lc code=start
class Solution(object):
    def countPairs(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        nums.sort()
        n = len(nums)
        i, j = 0, n - 1
        ans = 0
        while i < j:
            s = nums[i]+nums[j]
            if s >= target:
                j -= 1
            else:  # s < target
                # 相当于固定i后 右边比j小的都行
                ans += j-i
                i += 1
        return ans

# @lc code=end
