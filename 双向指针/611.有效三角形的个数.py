#
# @lc app=leetcode.cn id=611 lang=python
#
# [611] 有效三角形的个数
# 三角形成立是大边决定的，不是小边。固定大边后，双指针才能快速统计组合。
# 使用双指针是为了快速筛选

# @lc code=start
class Solution(object):
    def triangleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        nums.sort()
        ans = 0
        # 没明白这样写为什么错？
        # for i in range(0, n-1):
        #     j = i + 1
        #     k = n - 1
        #     while j < k:
        #         s = nums[i]+nums[j]
        #         if s > nums[k]:
        #             ans += (k-j)
        #             k -= 1
        #         else:
        #             j += 1
        for k in range(n-1, 1, -1):
            i = 0
            j = k-1  # 快速排除
            while i < j:
                s = nums[i] + nums[j]
                if s > nums[k]:
                    ans += j-i
                    j -= 1
                else:
                    i += 1
        return ans
# @lc code=end
