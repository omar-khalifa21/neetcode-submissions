class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
       
        maxc = 0
        for i in nums :
            if (i-1) not in numset:
                 count = 0
                 while (i+count) in numset:
                    count+=1
                 maxc = max(maxc , count)   



        
        return maxc

          




        
        