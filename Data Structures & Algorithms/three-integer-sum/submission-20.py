class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        for i in range(len(nums)-2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i-1]:
                continue
            lf = i+1
            rt = len(nums)-1
            while lf < rt:
                re = nums[lf] + nums[rt]
                if nums[i] + re == 0:
                    result.append([nums[i],nums[lf],nums[rt]])
                    lf += 1
                    rt -= 1
                    while nums[lf] == nums[lf-1] and lf < rt:
                        lf += 1
                    while nums[rt] == nums[rt+1] and lf < rt:
                        rt -= 1
                elif nums[i] + re < 0:
                    lf += 1
                    while nums[lf] == nums[lf-1] and lf < rt:
                        lf += 1
                else:
                    rt -= 1
                    while nums[rt] == nums[rt+1] and lf < rt:
                        rt -= 1
        return result