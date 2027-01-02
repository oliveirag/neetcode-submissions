"""
OPTIMAL SOLUTION using hash maps

UNDERSTAND:
input: list of ints, and an int target representing the # we are trying to add up to
output: list with the two indices adding up to target

MATCH:
dictionaries / hash maps

PLAN:
create a dict
for each number and index in the list
initialize the difference (target - curr number)
check if the difference exists in our hashmap
if it does return the list of that index and our current index
if not, add the value to our hash map
"""

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        new_dict = {}

        for index, number in enumerate(nums):
            difference = target - number
            if difference in new_dict:
                return [new_dict[difference], index]
            new_dict[number] = index

        
        