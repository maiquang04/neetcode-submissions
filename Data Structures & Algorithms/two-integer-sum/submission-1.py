class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        foo = {}

        for i, num in enumerate(nums):
            val = target - num
            if val in foo:
                return [foo[val], i]
            foo[num] = i

        return None