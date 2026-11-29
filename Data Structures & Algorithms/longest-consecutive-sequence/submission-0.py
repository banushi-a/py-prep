class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        Ideas:
        I want to quickly determine if an element exists in the list
        """

        numsSet = set(nums)
        out = 0

        for num in nums:
            # we only want to consider the lowest number in a consecutive sequence (chain)
            if (num-1) in numsSet: continue
            curr_num = num
            curr_len = 0
            while curr_num in numsSet:
                curr_len += 1
                curr_num += 1
            out = max(out, curr_len)

        return out