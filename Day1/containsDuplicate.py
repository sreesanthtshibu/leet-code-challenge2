class Solution(object):
    def containsDuplicate(self,nums):
        s =set()
        for  num in nums:
            if num in s:
                return True
            s.add(num)
        return False
obj = Solution()
print(obj.containsDuplicate([1,2,3,4,5,2,6,7,8]))
