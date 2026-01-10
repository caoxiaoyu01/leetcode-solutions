#
# @lc app=leetcode.cn id=2187 lang=python3
#
# [2187] 完成旅途的最少时间
#

from bisect import bisect_left

# @lc code=start


class Solution:
    def minimumTime(self, time: List[int], totalTrips: int) -> int:

        # 对于k时间完成旅途的数量 totalTrips = sum(nums[i]/k)
        # 最快的车都不能完成一趟旅途
        time.sort()
        L = min(time)
        # 最快的车完成 totalTrips需要的时间
        R = totalTrips*min(time)

        while L < R:
            mid = (L+R)//2

            # 二分法 对时间
            trips = sum(mid//t for t in time)
            if trips >= totalTrips:  # nums[mid] >= target
                R = mid
            else:  # nums[mid]< target
                L = mid+1
        # L -> R是连续的数字，可以直接返回L
        return L

'''
高级写法
class Solution:
    def minimumTime(self, time: List[int], totalTrips: int) -> int:
        check = lambda x: sum(x // t for t in time) >= totalTrips
        min_t = min(time)
        # bisect_left 需要用左闭右开区间
        left = min_t
        right = min_t * totalTrips
        return bisect_left(range(right), True, left, key=check)

作者：灵茶山艾府
链接：https://leetcode.cn/problems/minimum-time-to-complete-trips/solutions/1295955/er-fen-da-an-python-yi-xing-gao-ding-by-xwvs8/
来源：力扣（LeetCode）
著作权归作者所有。商业转载请联系作者获得授权，非商业转载请注明出处。
'''
# @lc code=end
