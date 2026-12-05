class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        track ={}
        leng = len(nums)
        for i in range(0,leng):
            k = target - nums[i]
            if k in track:
                return [min(track[k],i),max(track[k],i)]
            track[nums[i]]=i    
           

        
                

            
        

        