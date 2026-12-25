class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
     
        n=len(nums)
        if n==0:
            return 0
        st=set()
        longest=1
        for num in nums:
            st.add(num)

        for num in st:
            if num-1 not in st:
                x=num
                cnt=1

                while x+1 in st:
                    x+=1
                    cnt+=1

                longest=max(longest,cnt)

        
        return longest