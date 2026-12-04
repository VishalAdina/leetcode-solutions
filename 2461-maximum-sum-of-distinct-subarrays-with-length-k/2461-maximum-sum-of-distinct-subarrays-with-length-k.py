class Solution(object):
    def maximumSubarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """

        freq = {}
        window_sum = 0
        maxi = 0
        left = 0

        for right in range(len(nums)):

            x = nums[right]
            window_sum += x
            freq[x] = freq.get(x,0) + 1

            if right - left + 1 > k:
                y = nums[left]
                window_sum -= y

                freq[y] -= 1
                if freq[y] == 0:
                    del freq[y]

                left += 1

            if right - left + 1 == k and len(freq) == k:
                maxi = max(maxi , window_sum)

        return maxi


        


