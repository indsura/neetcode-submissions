class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        strLens={}
        for x in strs:
            strLens[len(x)]=x
        
        testStr = strLens[min(strLens.keys())]
        newList=[]
        for x in strs:
            newList.append(x[:len(testStr)])
        
        newminStr = "".join(newList)
        match = 0
        
        for i in range(len(testStr)):
            if len(set(newminStr[i::len(testStr)])) ==1:
                match+=1
            else:
                break
        # match=0
        # for i in range(len(strs)):
        #     if strs[i][i]== strs[1][i]==strs[2][i]:
        #         match+=1
        #     else:
        #         match+=0
        
        if match:
            return newminStr[:match]
        else:
            return ""