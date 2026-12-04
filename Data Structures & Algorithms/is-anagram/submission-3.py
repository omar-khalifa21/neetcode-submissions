class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False
        track = {}
        for i in s:
            track[i] = track.get(i,0)+1
        for i in t:
            track[i] = track.get(i, 0) - 1

        for i in track.values():
            if i != 0:
                return False
        return True        




        