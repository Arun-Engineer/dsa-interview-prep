# Given a list of numbers that is not sorted and a target, return the positions of the
# two numbers that add up to the target. Assume exactly one answer exists.

# Restate: given the list of unsorted numbers we have to find the pair that matches when summed up to the target. if matches return the positions of pairs in original unsorted one.
# Ask 1: what if it has duplicates -> 
# Ask 2: what if it has no pairs return none or empty.
# start : 9: 14 end 9: 28

def unsorted_pairs(a: list, target: int):

    seen = {}

    for i, value in enumerate(a):

        needed = target - value

        if needed in seen:
            return [seen[needed], i]
        seen[value] = i
    return []

assert unsorted_pairs([2, 7, 11, 15], 9) == [0, 1]
assert unsorted_pairs([3, 2, 4],6) == [1, 2]
assert unsorted_pairs([3, 3], 6) == [0, 1]
assert unsorted_pairs([], 2) == []
print("All Tests passed")