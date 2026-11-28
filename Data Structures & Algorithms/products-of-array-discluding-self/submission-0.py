class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        productToLeft = [1] * len(nums)
        productToRight = [1] * len(nums)

        for i in range(len(nums)):
            if i == 0: continue
            j = len(nums)-1-i
            productToLeft[i] = productToLeft[i-1]*nums[i-1]
            productToRight[j] = productToRight[j+1]*nums[j+1]

        return [i * j for i, j in zip(productToLeft, productToRight)]
