class Solution:
    def findMin(self, nums: List[int]) -> int:
        def search(left: int, right: int) -> int:
            if (left == right):
                return nums[left]
            else:
                midpoint = (left+right) // 2
                if (nums[midpoint] < nums[right]):
                    return search(left, midpoint)
                else:
                    return search(midpoint+1, right)
        return search(0, len(nums)-1)

