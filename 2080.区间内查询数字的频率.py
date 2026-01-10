#
# @lc app=leetcode.cn id=2080 lang=python3
#
# [2080] 区间内查询数字的频率
#
from bisect import bisect_left
from collections import defaultdict


# @lc code=start
class RangeFreqQuery:

    def __init__(self, arr: List[int]):
        # 缺少某个key时会自动创造空的list
        dict = defaultdict(list)
        # 枚举返回下标i和key的值x
        for i, x in enumerate(arr):
            dict[x].append(i)
        # 存入的下标天然有序
        self.dict = dict

    def query(self, left: int, right: int, value: int) -> int:
        # 返回是key对应的list
        dict_query = self.dict[value]
        # 等价 bisect_right(a, right) ==bisect_left(a, right+1)
        return bisect_left(dict_query, right+1)-bisect_left(dict_query, left)


# Your RangeFreqQuery object will be instantiated and called as such:
# obj = RangeFreqQuery(arr)
# param_1 = obj.query(left,right,value)
# @lc code=end
