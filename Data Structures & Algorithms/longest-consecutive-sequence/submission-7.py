class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if not nums:
            return 0

        combos = []
        curr_combo = 1
        nums = list(set(nums))
        nums.sort()
        print(nums)

        for i in range(len(nums)-1):
            diff = nums[i+1] - nums[i]
            if diff == 1:
                curr_combo += 1
            else:
                combos.append(curr_combo)
                curr_combo = 1
        combos.append(curr_combo)


        return max(combos)
