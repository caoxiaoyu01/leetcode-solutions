#
# @lc app=leetcode.cn id=199 lang=python3
#
# [199] 二叉树的右视图
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        ans = []

        def f(node, depth):
            if node is None:
                return
            # 新的一层没有节点 就加入最右边的节点（如果左视图也是一样）
            if depth == len(ans):
                ans.append(node.val)
            # 类循环参数的改变在“递”中改变
            f(node.right, depth+1)
            f(node.left, depth+1)
        f(root, 0)
        return ans

# @lc code=end
