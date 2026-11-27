class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #sorting the numbers:
        nums.sort()
        #creating empty list for results:
        final=list()
        for i in range(len(nums)-2):
            if i >0 and nums[i] == nums[i-1]:
                continue
            left=i+1
            right=len(nums)-1
            while left < right:
                if(nums[i]+nums[left] + nums[right]==0):
                    final.append([nums[i], nums[left], nums[right]])
                    left+=1
                    right-=1
                    while left < right and nums[left] == nums[left-1]: # skipping if current left is equal to the previous left
                        left+=1
                elif nums[left] + nums[right] + nums[i]>0:#if sum is too big
                    right-=1
                elif nums[left] + nums[right] +nums[i]<0: # if sum is too small
                    left+=1
        return final