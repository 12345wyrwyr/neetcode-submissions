class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        for i in range(len(nums)-2):
            lf = i+1
            rt = len(nums)-1
            while lf < rt:
                re = nums[lf] + nums[rt]
                if nums[i] + re == 0:
                    if [nums[i],nums[lf],nums[rt]] not in result:
                        result.append([nums[i],nums[lf],nums[rt]])
                    lf += 1
                elif nums[i] + re < 0:
                    lf += 1
                else:
                    rt -= 1
        return result