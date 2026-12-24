class Solution(object):
    def letterCombinations(self, digits):
        nums = {"2": "abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
        res = []
        def recurrsion(i,currstr):
            if len(currstr) == len(digits):
                res.append(currstr)
                return
            for c in nums[digits[i]]:
                recurrsion(i+1,currstr + c)
        recurrsion(0,"")
        return res