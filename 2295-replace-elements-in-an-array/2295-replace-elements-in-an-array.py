class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = {num: i for i, num in enumerate(nums)}

        for old, new in operations:
            i = pos.pop(old)
            nums[i] = new
            pos[new] = i

        return nums