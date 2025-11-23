#
# @lc app=leetcode.cn id=18 lang=python
#
# [18] 四数之和
# 逻辑略不清晰
# 时间复杂度：O(n^3)
# 空间复杂度：O(logn)  排序需要的空间

# @lc code=start
class Solution(object):
    def fourSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        nums.sort()
        ans = []
        n = len(nums)
        for i in range(n-3):
            if i>0 and nums[i] == nums[i - 1]:  # 跳过重复数字
                continue
            for j in range(i+1, n-2):
                if j>(i+1) and nums[j] == nums[j - 1]:  # 跳过重复数字
                    continue
                m = j+1
                k = n-1
                while m < k:
                    s = nums[i]+nums[j]+nums[m]+nums[k]
                    if s == target:
                        ans.append([nums[i], nums[j], nums[m], nums[k]])
                        # 还要在大于m和小于k的范围内继续找
                        k -= 1
                        while m < k and nums[k] == nums[k+1]:
                            k -= 1
                        m += 1
                        while m < k and nums[m] == nums[m-1]:
                            m += 1
                    elif s > target:
                        k -= 1
                    else:
                        m += 1
        return ans


# @lc code=end
