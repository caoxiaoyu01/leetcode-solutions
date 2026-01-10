#
# @lc app=leetcode.cn id=2300 lang=python3
#
# [2300] 咒语和药水的成功对数
#

# @lc code=start
class Solution:
    def lower_bound(self, potions, flag):
        # 左闭右开
        l, r = 0, len(potions)
        while l < r:
            mid = (l+r)//2
            if potions[mid] >= flag:
                r = mid
            else:  # power_row[mid]< success
                l = mid+1
        return l

    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        # 先做相乘，写成矩阵的形式
        # =========== 创建矩阵的方法超出内存限制 ，但思路正确 ===============
        # powers_mat = [[s * p for p in potions] for s in spells]
        # ans = []
        # for i in powers_mat:
            
        #     ans_i = len(potions) - self.lower_bound(i, success)
        #     ans.append(ans_i)
        ans = []
        potions.sort()
        for s in spells:
            flag = success / s
            ans_i = len(potions) - self.lower_bound(potions, flag)
            ans.append(ans_i)
        return ans


# @lc code=end
