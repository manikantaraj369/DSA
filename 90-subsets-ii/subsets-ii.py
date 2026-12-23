class Solution(object):
    def subsetsWithDup(self, nums):
        nums.sort()
        n = len(nums)
        res = []
        def recurrsion(start,temp):
            res.append(temp[:])
            for i in range(start,n):
                if i > start and nums[i] == nums[i-1]:
                    continue
                temp.append(nums[i])
                recurrsion(i+1,temp)
                temp.pop()
        recurrsion(0,[])
        return res