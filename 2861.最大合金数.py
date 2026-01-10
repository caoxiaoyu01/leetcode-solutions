#
# @lc app=leetcode.cn id=2861 lang=python3
#
# [2861] 最大合金数
#

# @lc code=start
class Solution:
    def maxNumberOfAlloys(self, n: int, k: int, budget: int, composition: List[List[int]], stock: List[int], cost: List[int]) -> int:
        ans = 0
        max_need = min(stock) + budget  # 把花销全部花在某个材料上
        # 逐一判断每台机器
        for comp in composition:
            # 检查能不能生产num个合金
            def check(num: int) -> bool:
                money = 0  # 耗费钱财
                # 根据存量、构成、造价计算
                for s, com, c in zip(stock, comp, cost):
                    # 判断存量够不够
                    if s < com * num:
                        money += c*(com*num-s)
                        if money > budget:
                            return False
                return True

            left, right = 0, max_need + 1
            while left < right:
                mid = (left+right)//2
                if check(mid):
                    # 调大
                    left = mid+1
                else:
                    right = mid
            # left 是经过+1的 所以后面都要减去
            ans = max(ans, left - 1)
        return ans


# @lc code=end
