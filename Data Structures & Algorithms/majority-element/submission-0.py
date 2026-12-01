class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        map={}
        for i in nums:
            if i in map:
                map[i]+=1
            else:
                map[i]=1
        Max=0
        ans=-1
        for key,val in map.items():
            if Max<val:
                Max=val
                ans=key

        return ans

        