#
# @lc app=leetcode.cn id=15 lang=python
#
# [15] 三数之和
#
# 先写后优化
# 比较麻烦的点在于不能重复 其他类似于两数之和
# 使用while循环不熟悉

# 时间复杂度 排序O(nlogn) + O(n^2) = O(n^2)
# 空间复杂度 O(logn) 排序使用的栈空间

# @lc code=start
class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        ans = []
        nums.sort()
        n = len(nums)
        for i in range(0, n-2):
            # 不能重复
            if i > 0 and nums[i] == nums[i-1]:
                continue
            j = i+1
            k = n-1
           
            # 优化
            if nums[i]+nums[i+1]+nums[i+2] > 0:
                break
            if nums[i]+nums[-2]+nums[-1] < 0:
                continue

            while j < k:
                s = nums[i]+nums[j]+nums[k]
                if s < 0:
                    j += 1
                elif s > 0:
                    k -= 1
                else:
                    ans.append([nums[i], nums[j], nums[k]])
                    j += 1
                    # j 和 k 不能重复
                    while j < k and nums[j] == nums[j-1]:
                        j += 1
                    k -= 1
                    while j < k and nums[k] == nums[k+1]:
                        k -= 1
        return ans
# @lc code=end
