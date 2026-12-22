class Solution(object):
    def combinationSum2(self, nums, target):
        nums.sort()
        n = len(nums)
        res = []
        temp = []
        def recurssion(start,rem):
            if rem == 0:
                res.append(temp[:])
                return
            for i in range(start,n):
                if i > start and nums[i] == nums[i - 1]:
                    continue
                if nums[i] > rem:
                    break
                temp.append(nums[i])
                recurssion(i+1,rem - nums[i])
                temp.pop()
        recurssion(0,target)
        return res
