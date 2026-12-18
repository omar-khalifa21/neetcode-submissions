class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for i in strs :
            s = s + f"{len(i)}#{i}"
        return s    



    def decode(self, s: str) -> List[str]:
        if len(s) ==0:
            return []
        ls = []
        i  = 0
        j = 0
        while i < len(s):
            if s[j] == "#":
                length = int(s[i:j])
                word = s[j+1:j+length+1]
                i = j+1+length
                j =i
                ls.append(word)
            j+=1 
        if len(ls) == 0 :
            ls.append("")
          

        return ls   



    
            

