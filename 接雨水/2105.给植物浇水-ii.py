#
# @lc app=leetcode.cn id=2105 lang=python
#
# [2105] 给植物浇水 II
#

# @lc code=start
class Solution(object):
    def minimumRefill(self, plants, capacityA, capacityB):
        """
        :type plants: List[int]
        :type capacityA: int
        :type capacityB: int
        :rtype: int
        """
        n = len(plants)
        left, right = 0, n-1
        ans = 0
        cap_A = capacityA
        cap_B = capacityB

        while left < right:
            if cap_A < plants[left]:
                ans += 1
                cap_A = capacityA
            # 不要else 这里是每次循环都要做的事情
            cap_A -= plants[left]
            left += 1

            if cap_B < plants[right]:
                ans += 1
                cap_B = capacityB

            cap_B -= plants[right]
            right -= 1

        # 所有结束之后再判断
        if left == right and max(cap_A, cap_B) < plants[left]:
            ans += 1

        return ans
        

# 时间复杂度：O(n)
# 空间复杂度：O(1)

# @lc code=end
