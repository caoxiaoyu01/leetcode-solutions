#
# @lc app=leetcode.cn id=206 lang=python3
#
# [206] 反转链表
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
            
        
# @lc code=end

