class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        track = {}
        l ,r = 0 ,0 
        maxw =0



        for r in range(len(s)):
         track[s[r]] = track.get(s[r],0)+1
         window = r-l+1
         while window - max(track.values()) > k:
            track[s[l]]-=1
            l+=1
            window-=1
            
         maxw = max(window,maxw) 

        return max(window,maxw)  

        
    
        