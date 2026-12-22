class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        track = {}
        maxw = 0
        l = 0 
        r = 0

        for r in range(len(s)):
            track[s[r]] = track.get(s[r], 0)+1
            window = (r-l)+1
            v = max(track.values())
            while window - v > k:
                track[s[l]]-=1
                l+=1
                v = max(track.values())
                window = (r-l)+1
                maxw = max(maxw,window)

        return max(window,maxw)        




        
    
        