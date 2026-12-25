class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mpp={}
        for i in range(len(nums)):
            compliment=target-nums[i]
            if compliment in mpp:
                return [mpp[compliment],i]
            
            mpp[nums[i]]=i

        
        