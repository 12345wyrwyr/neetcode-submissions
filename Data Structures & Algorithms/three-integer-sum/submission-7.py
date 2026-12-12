class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        dic = {}
        temp = []
        result = []
        nums.sort()
        for i in range(len(nums)):
            temp = nums[i+1:]
            lf = 0
            rt = len(nums) -i -2
            while lf < rt:
                re = temp[lf] + temp[rt]
                if nums[i] + re == 0:
                    if [nums[i],temp[lf],temp[rt]] not in result:
                        result.append([nums[i],temp[lf],temp[rt]])
                    lf += 1
                elif nums[i] + re < 0:
                    lf += 1
                else:
                    rt -= 1
        return result