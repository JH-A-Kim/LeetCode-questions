class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        # to find the answer we can use binary search on the possible range of values so we take the middle point and take the sum of the values that match the condition of being less than or equal to the middle point and then if there is more than what should be on the left side because it should be == mid then we simply start searching on that side if not we start searching on the right side until the left and right sides match each other.

        l, r = 0, len(nums) - 1

        while l<r:
            mid = (l+r)//2

            count = sum(x<=mid for x in nums)

            if count>mid:
                r = mid
            else:
                l = mid + 1
        return l