"""
UNDERSTAND
input - list of strings
output - list of lists (of strings)
edge case: list is empty

MATCH
dictionaries

PLAN

"""

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        for string in strs:
            sortedS = ''.join(sorted(string))
            if sortedS not in res:
                res[sortedS] = []    
            res[sortedS].append(string)
        return list(res.values())
            