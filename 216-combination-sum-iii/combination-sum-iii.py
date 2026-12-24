class Solution(object):
    def combinationSum3(self, k, n):
        nums = [1,2,3,4,5,6,7,8,9]
        n1 = len(nums)
        res = []
        def recurrsion(i,temp,summ):
            if len(temp) == k:
                if summ == n:
                    res.append(temp[:])
                    return
                return
            if i == n1 or summ > n:
                return
            temp.append(nums[i])
            summ += nums[i]
            recurrsion(i+1,temp,summ)
            temp.pop()
            summ -= nums[i]
            recurrsion(i+1,temp,summ)
        recurrsion(0,[],0)
        return res