#
# @lc app=leetcode.cn id=2487 lang=python3
#
# [2487] 从链表中移除节点
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(seif, head: Optional[ListNode]) -> Optional[ListNode]:
        pre = None
        cur = head
        while cur:
            nxt = cur.next
            cur.next = pre
            pre = cur
            cur = nxt
        return pre

    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 反转链表 去掉比cur小的
        head1 = self.reverseList(head)
        # 直接从head开始，因为尾节点一定保留
        cur = head1
        while cur and cur.next:
            if cur.next.val < cur.val:
                cur.next = cur.next.next
            else:
                cur = cur.next

        return self.reverseList(head1)
# @lc code=end
