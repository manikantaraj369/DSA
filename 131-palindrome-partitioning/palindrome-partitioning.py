class Solution(object):
    def partition(self, s):

        res = []
        n = len(s)

        def is_palindrome(left,right):
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True
        def recurrsion(i,temp):
            if i == n:
                res.append(temp[:])
                return 
            for end in range(i,n):
                if is_palindrome(i,end):
                    temp.append(s[i:end+1])
                    recurrsion(end+1,temp)
                    temp.pop()
        recurrsion(0,[])
        return res