class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        if len(strs) == 0:
            return ""

        longest_prefix_possible_len = float('inf')
        longestCommonPrefix = ""
        left = 0
        
        for i in strs:
            if longest_prefix_possible_len > len(i):
                longest_prefix_possible_len = len(i)
                longestCommonPrefix = i
    

        for i in range(longest_prefix_possible_len):
            left = 0
            while left < len(strs):
                if longestCommonPrefix[i] != strs[left][i]:
                    return longestCommonPrefix[:i]
                left += 1

        return longestCommonPrefix