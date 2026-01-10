#
# @lc app=leetcode.cn id=104 lang=python3
#
# [104] 二叉树的最大深度
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # # 解法一：
        # # 空树
        # if root is None:
        #     return 0
        # l_depth = self.maxDepth(root.left)
        # r_depth = self.maxDepth(root.right)
        # return max(l_depth, r_depth)+1

        # 解法二：
        # 遍历整个数，同时维护全局变量记录深度
        ans = 0

        def f(node, cnt):
            if node == None:
                return
            cnt += 1
            nonlocal ans
            ans = max(ans, cnt)
            f(node.left, cnt)
            f(node.right, cnt)
        f(root, 0)

        return ans

# @lc code=end
