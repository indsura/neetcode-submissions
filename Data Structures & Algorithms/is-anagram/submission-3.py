class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashS = {i:0 for i in s}
        hashT = {i:0 for i in t}
        if len(s)!=len(t):
            return False
        
        for i in s:
            hashS[i]+=1
        for j in t:
            hashT[j]+=1
        if hashS == hashT:
            return True
        
        return False
