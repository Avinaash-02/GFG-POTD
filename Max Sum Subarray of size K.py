class Solution:
    def maxSubarraySum(self, arr, k):
        # code here
        window_sum = sum(arr[:k])
        max_sum = window_sum
        ln = len(arr)
        for i in range(k,ln):
            window_sum += arr[i]
            window_sum -= arr[i-k]
            max_sum = max(window_sum , max_sum)
        return max_sum
