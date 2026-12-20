class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:

        ans = nums.copy()
        nums.clear()

        for n in ans:
            if n != val:
                nums.append(n)

        k = len(nums)
        return k 

        