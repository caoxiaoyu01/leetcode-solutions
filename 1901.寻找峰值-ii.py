#
# @lc app=leetcode.cn id=1901 lang=python3
#
# [1901] 寻找峰值 II
#

# @lc code=start
class Solution:
    def findPeakGrid(self, mat: List[List[int]]) -> List[int]:
        # 类似于二维数组查找峰值[169], 这里行最大值在行间比较
        m, n = len(mat), len(mat[0])
        left, right = 0, m-1
        # 左开右闭
        while left < right:
            mid = (left+right)//2
            max_value = max(mat[mid])
            if max_value > mat[mid+1][mat[mid].index(max_value)]:
                right = mid
            else:
                left = mid + 1
        return [left, mat[left].index(max(mat[left]))]
# @lc code=end
