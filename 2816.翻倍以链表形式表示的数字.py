#
# @lc app=leetcode.cn id=2816 lang=python3
#
# [2816] 翻倍以链表形式表示的数字
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        pre = None
        cur = head
        while cur:
            nxt = cur.next
            # 修改指针方向
            cur.next = pre
            pre = cur
            cur = nxt
        # 这里循环结束之后 pre -> 最后一个node   cur -> None
        return pre

    def doubleIt(self, head: Optional[ListNode]) -> Optional[ListNode]:
        head = self.reverseList(head)

        cur = dummy = ListNode()
        carry = 0
        
        while head or carry != 0:
            if head is None:
                cur.next = ListNode(carry)
                carry = 0
            else:
                total = head.val * 2 + carry
                cur.next = ListNode(total % 10)
                carry = total // 10
                head = head.next

            cur = cur.next

        return self.reverseList(dummy.next)
# @lc code=end
