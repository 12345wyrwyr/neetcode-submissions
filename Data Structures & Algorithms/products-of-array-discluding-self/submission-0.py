class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        num_user = 1
        flag = 0
        for i in nums:
            if i != 0:
                num_user = num_user * i
            else:
                if flag != 1:
                    flag = 1
                else:
                    return [0 for _ in range(len(nums))]

        for i in range(len(nums)):
            if nums[i] != 0 and flag != 1:
                nums[i] = int(num_user / nums[i])
            elif nums[i] != 0 and flag == 1:
                nums[i] = 0
            else:
                nums[i] = num_user
        return nums