#
# @lc app=leetcode.cn id=33 lang=python3
#
# [33] 搜索旋转排序数组
#
from bisect import bisect_left

# @lc code=start


class Solution:
    # 153. 寻找旋转排序数组中的最小值（返回的是下标）
    def minValue(self, nums: List[int]) -> int:
        r_nums = nums[-1]
        # 闭区间写法
        left, right = 0, len(nums)-1
        while left < right:
            mid = (left+right)//2
            if nums[mid] > r_nums:
                left = mid+1
            else:
                right = mid
        return left

    def search(self, nums: List[int], target: int) -> int:
        min_flag = self.minValue(nums)
        r_nums = nums[-1]
        if target > r_nums:  # 在左侧
            # 查找范围是[0, min_flag]
            left = bisect_left(nums[: min_flag], target)
            return left if nums[left] == target else -1
        elif target < r_nums:  # 在右侧
            # 注意这里返回的是子数组的下标，要加上min_flag
            left = bisect_left(nums[min_flag:], target)
            return min_flag + left if nums[min_flag + left] == target else -1
        else:  # target == r_nums
            return len(nums)-1


# @lc code=end
