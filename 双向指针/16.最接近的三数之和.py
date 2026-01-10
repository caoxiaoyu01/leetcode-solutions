#
# @lc app=leetcode.cn id=16 lang=python
#
# [16] 最接近的三数之和
#

# @lc code=start
class Solution(object):
    def threeSumClosest(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        n = len(nums)
        min_diff = 10000000
        nums.sort()
        for i in range(n - 2):
            # if i > 0 and nums[i] == nums[i-1]:
            #     continue
            j = i + 1
            k = n - 1

            # 优化1 最小三个加起来大于target，直接返回：
            s= nums[0] + nums[1] + nums[2]
            if s > target:
                return s
            
            # 优化2 最大三个加起来小于target，直接返回：
            s = nums[-1] + nums[-2] + nums[-3]
            if s < target:
                return s
            
            # 优化3 i 和最大的两个
            s = nums[i] + nums[-1] + nums[-2]
            if s < target:
                if abs(s-target) < abs(min_diff):
                    min_diff = s - target
                    ans = s
                continue

            while j < k:
                s = nums[i] + nums[j] + nums[k]
                if s == target:
                    return target
                elif s < target:
                    if abs(s-target) < abs(min_diff):
                        min_diff = s - target
                        ans = s
                    j += 1
                else:
                    if abs(s-target) < abs(min_diff):
                        min_diff = s - target
                        ans = s
                    k -= 1
        return ans

# 使用双指针，注意没有排序去重
# 时间复杂度 O(n^2)
# 空间复杂度 O(logn) 排序的空间复杂度
# @lc code=end
