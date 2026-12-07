class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # plan: no extra memory
        # sort from the back, guaranteed not to override anything in nums1 since
        # the last n places of num1 are non-valid, which could fit nums2 entirely
        placeToAppend = len(nums1) - 1
        i, j = m - 1, n -1

        # one of the arrays has to run out first 
        while i >= 0 and j >= 0:
            if nums1[i] > nums2[j]:
                nums1[placeToAppend] = nums1[i]
                i -= 1
            else:
                nums1[placeToAppend] = nums2[j]
                j -= 1
            placeToAppend -=1
        
        # if nums2 ran out first, we're done since arr1 is already sorted at the beginning
        if j < 0:
            return

        # otherwise, we need to append nums2 into nums1 at the front
        for k in range(j+1):
            nums1[k] = nums2[k]


