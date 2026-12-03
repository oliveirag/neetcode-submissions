"""
UNDERSTAND
input - list of strings
output - list of lists (of strings)
edge case: list is empty

MATCH
dictionaries

PLAN
initialize empty dict
for each string in strs
create a sorted variable of that string
if that sorted variable is not in the dict
    initialize the sorted variable key as an empty list
then add the current string as the dictionary value
convert the dict's values into a plain list of lists then return it as the answer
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
            