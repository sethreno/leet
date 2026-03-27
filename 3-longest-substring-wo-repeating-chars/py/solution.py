class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max = 0
        left = 0
        last_ch_index = {}
        length = len(s)
        for right, ch in enumerate(s):
            if ch in last_ch_index and last_ch_index[ch] >= left:
                left = last_ch_index[ch] + 1

            last_ch_index[ch] = right
            
            current_length = right - left + 1
            remain = length - right
            if (current_length + remain < max):
                break
            
            if current_length > max:
                max = current_length

        return max
