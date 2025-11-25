#
# @lc app=leetcode.cn id=42 lang=python
#
# [42] 接雨水
# 对于一个位置，能接雨水的量取决于其左右两边的最大高墙中较短的一个，
# 如果这个短的高墙比本身高就有雨水，否则就没有雨水
# 使用相向双指针去保留左右两边最大的墙，也就是前缀和后缀

# @lc code=start
class Solution(object):
    def trap(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        n = len(height)
        left, right = 0, n-1
        pre_h = height[0]
        suf_h = height[n-1]
        ans = 0
        while left <= right:
            pre_h = max(pre_h, height[left])
            suf_h = max(suf_h, height[right])
            if pre_h < suf_h:
                ans += pre_h - height[left]
                left += 1
            else:
                ans += suf_h - height[right]
                right-=1
        return ans
    # 时间复杂度 O(n) 使用双指针的空间复杂度单遍都是O(n)
    # 空间复杂度 O(1) 比数组方法优化在这里

    
    # 解法2：用数组记下每个位置的前后缀 最后做相减
    # 时间复杂度: O(n)*3 = O(n)
    # 空间复杂度：O(n)
        # ans = 0
        # n = len(height)
        # pre_arr = [height[0]]*n
        # suf_arr = [height[n-1]]*n

        # # 要特别小心范围
        # for i in range(1, n):
        #     pre_arr[i] = max(pre_arr[i-1], height[i])
        # for i in range(n-2, -1, -1):
        #     suf_arr[i] = max(suf_arr[i+1], height[i])

        # for h, pre, suf in zip(height, pre_arr, suf_arr):
        #     ans += min(pre, suf) - h
        # return ans
    
# @lc code=end
