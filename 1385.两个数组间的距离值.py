#
# @lc app=leetcode.cn id=1385 lang=python3
#
# [1385] 两个数组间的距离值
#
from bisect import bisect_left

# @lc code=start


class Solution:
    def findTheDistanceValue(self, arr1: List[int], arr2: List[int], d: int) -> int:
        arr2.sort()
        ans = 0
        for a1 in arr1:
            # 对于a2, 在 [a1-d, a1+d]这个范围内都不满足条件
            # 可以把两端用二分法插入 arr2中，查看位置
            # bisect_left相当于左闭右开区间
            left = bisect_left(arr2, a1-d)
            right = bisect_left(arr2, a1+d+1)
            # 另一种方法说明if i == len(arr2) or arr2[i] > x + d
            if left == right:  # 两个区间内没有元素，说明符合条件
                ans += 1
        return ans


# @lc code=end
