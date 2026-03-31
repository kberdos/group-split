from collections import defaultdict
import heapq


"""
n: the number of users
transactions: shaped as ["owes,owed,amt"]
e.g. ["1,2,29.30"] means that #1 owes #2 $29.30
"""


def calculate_split(n, transactions):
    # pop items for a heap, assuming we're treating it like a maxheap
    def maxheap_pop(heap):
        res = heapq.heappop(heap)
        return (-res[0], res[1])
    amounts = defaultdict(float)  # dict of (id, amount OWED)
    for s in transactions:
        t = s.split(",")
        amt = float(t[2])
        amounts[int(t[0])] -= amt
        amounts[int(t[1])] += amt

    # generate two maxheaps for owes and owed
    owes, owed = [], []
    heapq.heapify(owes)
    heapq.heapify(owed)
    for id in amounts.keys():
        amt = amounts[id]
        amt = round(amt, 2)
        if amt < 0:  # owes
            heapq.heappush(owes, (amt, id))
        elif amt > 0:  # owed
            heapq.heappush(owed, (-amt, id))

    output = [[0 for _ in range(n)] for _ in range(n)]
    while (owes):
        owes_amt, owes_id = maxheap_pop(owes)
        while owes_amt > 0:
            assert owed
            owed_amt, owed_id = maxheap_pop(owed)
            amt = min(owes_amt, owed_amt)
            owes_amt -= amt
            owed_amt -= amt
            if owed_amt > 0:
                heapq.heappush(owed, (-owed_amt, owed_id))
            output[owes_id][owed_id] += amt

    return output
