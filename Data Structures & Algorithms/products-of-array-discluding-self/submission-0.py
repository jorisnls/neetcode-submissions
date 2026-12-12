class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        products = [1]
        for i in range(1, len(nums)):
            products.append(products[i-1] * nums[i-1])
        
        right = 1
        for i in range(len(nums)-2, -1, -1):
            products[i] *= nums[i+1] * right
            right *= nums[i+1]
        
        return products