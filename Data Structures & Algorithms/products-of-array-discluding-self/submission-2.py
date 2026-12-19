class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = []
        post = []
        prod = 1
        res = []
        for i in nums:
            prod = prod* i
            pre.append(prod)
        prod = 1    
        for i in range(len(nums)-1,-1,-1):
                prod = prod*nums[i]
                post.append(prod)
        post.reverse()        
        for i in range(len(nums)):
            if i ==0:
                res.append(post[i+1])
            elif i == len(nums)-1:
                res.append(pre[i-1])
            else:
                res.append(post[i+1]*pre[i-1])        




            
     
           

           

        return res        

        