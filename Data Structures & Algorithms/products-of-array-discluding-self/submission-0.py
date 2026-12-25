class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_array=[]
        suffix_array=[]
        answer=[]
        pre_cal=1
        for i in range(len(nums)):
            prefix_array.append(pre_cal)
            pre_cal*=nums[i]

        post_cal=1
        for i in range(len(nums)-1,-1,-1):
            suffix_array.append(post_cal)
            post_cal*=nums[i]

        suffix_array=suffix_array[::-1]
        for i in range(len(nums)):
            answer.append(prefix_array[i]*suffix_array[i])


        return answer
