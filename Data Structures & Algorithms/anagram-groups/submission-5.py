class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        setStrs={}
        set1={}
        for i in range(len(strs)):
            if "".join(sorted(strs[i])) not in set1:
                #print("".join(sorted(set(strs[i])))," not in ", set1)
                set1["".join(sorted(strs[i]))] = [i]
            else:
                #print("".join(sorted(set(strs[i]))),"  in ", set1)
                set1["".join(sorted(strs[i]))].append(i)
        #print("set1",set1)
        masterList=[]
        smolList = []
        for x in set1:
            for y in set1[x]:
                smolList.extend([strs[y]])
            masterList.append(smolList)
            smolList=[]
        return masterList
        # for i in range(len(set1)):
        #     if strs[i] in setStrs:
        #         setStrs[strs[i]].append(i)
        #     else:
        #         setStrs[strs[i]] = [i]
        
        # print("set1",set1)
        # return 
        #     setStrs[i]=set(strs[i])
        
        # for x in setStrs:
        #     if setStrs.values().count()
