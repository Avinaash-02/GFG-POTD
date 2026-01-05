class Solution:
    def maxSubarrayXOR(self, arr, k):
        # code here
        window_xor = 0
        for i in range(k):
            window_xor ^= arr[i]
        max_sum = window_xor
        for i in range(k,len(arr)):
            window_xor ^= arr[i]
            window_xor ^= arr[i-k]
            max_sum = max(max_sum , window_xor)
        return max_sum

