#
# @lc app=leetcode.cn id=11 lang=python
#
# [11] 盛最多水的容器
# 任意两个线组成的容器容量由短边决定，对于两个线之间的其他线：
# 1.线比短边高，盛水量由短边决定是，且宽变窄了，容量变小
# 2.线比短边短，短边变短，且宽变窄了，容量变小
# 直接使用双向链表从两边遍历, 每次判断时把短边扔掉

# 时间复杂度：O(n)
# 空间复杂度 O(1)

# @lc code=start
class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        n = len(height)
        ans = 0
        left, right = 0, n-1
        while left < right:
            area = (right-left)*min(height[left], height[right])
            ans = max(ans, area)
            if height[left] <= height[right]:
                left += 1
            else:
                right -= 1
        return ans


# @lc code=end
