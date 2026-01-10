#
# @lc app=leetcode.cn id=876 lang=python3
#
# [876] 链表的中间结点
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 快慢指针
        slow = head
        fast = head
        # 奇数个节点fast指向尾节点
        # 偶数个fasf指向空（因为规定返回中间的右边节点）
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

# @lc code=end
