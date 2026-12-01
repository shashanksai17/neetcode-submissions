class Solution:
    def maxDifference(self, s: str) -> int:
        map={}
        for i in s:
            if i in map:
                map[i]+=1
            else:
                map[i]=1
        max1=0
        max2=float('inf')
        for key,val in map.items():
            if(val%2!=0):max1=max(max1,val)
            else:
                max2=min(max2,val)
        return max1-max2
