#
# @lc app=leetcode.cn id=167 lang=python
#
# [167] 两数之和 II - 输入有序数组
#

# @lc code=start
class Solution(object):
    def twoSum(self, numbers, target):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        # 灵神方法 先排序，根据比较两头判断中间
        left = 0
        right = len(numbers) - 1
        while left < right:
            sum = numbers[left]+numbers[right]
            if sum == target:
                break
            elif sum < target:
                left += 1
            else:
                right -= 1

        return [left+1, right+1]
    
    # 时间复杂度：O(n)
    # 空间复杂度：O(1)
# @lc code=end
