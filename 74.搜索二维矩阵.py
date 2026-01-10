#
# @lc app=leetcode.cn id=74 lang=python3
#
# [74] 搜索二维矩阵
#

# @lc code=start
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # 直接转化成数组来查找
        m, n = len(matrix), len(matrix[0])
        # 左闭右开
        left, right = 0, m*n
        while left < right:
            mid = (left+right)//2
            # 对应到矩阵中取数
            x = matrix[mid//n][mid % n]
            if x == target:
                return True
            elif x < target:
                left = mid+1
            else:  # x>target
                right = mid
        # 这个写法如果target超大，会越界，加上left<m*n的限制
        return True if left<m*n and target == matrix[left//n][left % n] else False

# @lc code=end
