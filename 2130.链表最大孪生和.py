#
# @lc app=leetcode.cn id=2130 lang=python3
#
# [2130] 链表最大孪生和
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    # 找中间节点
    def midNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = head
        fast = head
        while fast:
            slow = slow.next
            fast = fast.next.next
        return slow

    # 反转链表
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        pre = None
        cur = head
        while cur:
            nxt = cur.next
            cur.next = pre
            pre = cur
            cur = nxt
        return pre

    def pairSum(self, head: Optional[ListNode]) -> int:
        ans = 0
        mid = self.midNode(head)
        head2 = self.reverseList(mid)
        while head2:
            ans = max(ans, head.val + head2.val)
            head = head.next
            head2 = head2.next
        return ans


# @lc code=end
