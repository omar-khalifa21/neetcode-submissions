class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t)>len(s):
            return ""
        need = {}
        want = {}
        l = 0
        r = 0
        mins = 0
        reached = 0
        window = float('infinity')

        for n in t:
            need[n] = need.get(n, 0) + 1

        target = len(need)

        for r in range(len(s)):
            if s[r] in t:
                want[s[r]] = want.get(s[r], 0) + 1

                if want[s[r]] == need[s[r]]:
                    reached += 1
                while reached == target:
                    if r-l+1 < window:
                     window = r-l+1
                     mins = l
                    if s[l] in need:
                        want[s[l]]-=1
                        if want[s[l]] <need[s[l]]:
                            reached-=1
                    l+=1  

        if window ==  float('inf'):
            return ""           




           
                

        return s[mins:mins+window]