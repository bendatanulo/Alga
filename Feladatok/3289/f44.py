class Solution(object):
    def getSneakyNumbers(self, nums):
        """
        :type nums: List[int]
        :type num2: List[int]
        """
        doubleArray = []
        n = len(nums)

        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] == nums[j]:
                    doubleArray.append(nums[j])

        return doubleArray