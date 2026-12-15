# Part B 
#should_abstain

hits = [
    {"text": "Perishable items: report within 2 hours with a photo", "source": "refunds.md", "section": "Perishable items", "distance": 0.391},
    {"text": "Refund timelines: UPI 2-4 hours", "source": "refunds.md", "section": "Refund timelines", "distance": 0.52},
]

def should_abstain(hits, threshold= 0.6):

    # if hits is empty it should return TRUE
    # If hits contain values check for the top first distance
    # Then compare the first distance with the threshold.
    # if top is greater than threshold return TRUE else return False

    if hits == []:
        return True
    top = hits[0]["distance"]
    if top > threshold:
        return True
    return False

assert should_abstain([], 0.6) == True
assert should_abstain(hits, 0.6) is False
assert should_abstain(hits, 0.2) is True
print("should_abstain_passed")
