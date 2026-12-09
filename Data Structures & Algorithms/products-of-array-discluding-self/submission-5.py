class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l2r = []
        r2l = []

        for i in range(len(nums)):
            if i == 0:
                l2r.append(nums[i])
            else:
                l2r.append(nums[i] * l2r[i-1])

        r2l_i = 0
        for i in range(len(nums) - 1, -1, -1):
            if i == len(nums) - 1:
                r2l.append(nums[i])
            else:
                r2l.append(nums[i] * r2l[r2l_i-1])
            r2l_i += 1

        l = 0
        r = len(nums) - 1

        res = []
        while r > -1:
            l_mult, r_mult = 1, 1

            if l != 0:
                l_mult = l2r[l - 1]

            if r != 0:
                r_mult = r2l[r - 1]

            res.append(l_mult * r_mult)

            l += 1
            r -= 1

        return res