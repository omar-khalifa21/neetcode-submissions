class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        track = {}
      
        for i in nums :
            track[i]= track.get(i,0)+1
        pick = [[] for _ in range(len(nums) + 1)]   

        for num, count in track.items():
            pick[count].append(num) 
       

        ret = []
       
        for i in range(len(pick) - 1, 0, -1):
            for num in pick[i]:
                ret.append(num)
                if len(ret) == k:
                    return ret
                    
        
    