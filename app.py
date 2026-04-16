# Experiment No. 09 - Frequent Pattern Mining Algorithm (Apriori)

transactions = [
    ['I1', 'I2', 'I3'],
    ['I2', 'I3', 'I4'],
    ['I4', 'I5'],
    ['I1', 'I2', 'I4'],
    ['I1', 'I2', 'I3', 'I5'],
    ['I1', 'I2', 'I3', 'I4']
]

min_support = 3
min_confidence = 0.6


def is_subset(itemset, transaction):
    for item in itemset:
        if item not in transaction:
            return False
    return True


def get_support(itemset):
    count = 0
    for t in transactions:
        if is_subset(itemset, t):
            count += 1
    return count


def get_unique_items():
    items = []
    for t in transactions:
        for item in t:
            if item not in items:
                items.append(item)
    items.sort()
    return items


def generate_candidates(prev_itemsets, k):
    candidates = []
    for i in range(len(prev_itemsets)):
        for j in range(i + 1, len(prev_itemsets)):
            merged = []

            for item in prev_itemsets[i]:
                if item not in merged:
                    merged.append(item)

            for item in prev_itemsets[j]:
                if item not in merged:
                    merged.append(item)

            merged.sort()

            if len(merged) == k and merged not in candidates:
                candidates.append(merged)

    return candidates


def get_subsets(itemset):
    subsets = []
    n = len(itemset)

    for i in range(1, 2 ** n - 1):
        subset = []
        for j in range(n):
            if (i // (2 ** j)) % 2 == 1:
                subset.append(itemset[j])
        subsets.append(subset)

    return subsets


if __name__ == "__main__":

    print("DATASET:")
    for i in range(len(transactions)):
        print("T" + str(i + 1), ":", transactions[i])

    # STEP 1
    items = get_unique_items()
    print("\nSTEP 1: COUNT OF EACH ITEM (C1)")
    for item in items:
        print(item, ":", get_support([item]))

    # STEP 2
    L1 = []
    print("\nSTEP 2: FREQUENT 1-ITEMSETS (L1)")
    for item in items:
        support = get_support([item])
        if support >= min_support:
            L1.append([item])
            print(tuple([item]), ":", support)

    # STEP 3
    C2 = generate_candidates(L1, 2)
    print("\nSTEP 3: GENERATE C2")
    print([tuple(x) for x in C2])

    # STEP 4
    print("\nSTEP 4: COUNT SUPPORT FOR C2")
    for itemset in C2:
        print(tuple(itemset), ":", get_support(itemset))

    # STEP 5
    L2 = []
    print("\nSTEP 5: FREQUENT 2-ITEMSETS (L2)")
    for itemset in C2:
        support = get_support(itemset)
        if support >= min_support:
            L2.append(itemset)
            print(tuple(itemset), ":", support)

    # STEP 6
    C3 = generate_candidates(L2, 3)
    print("\nSTEP 6: GENERATE C3")
    print([tuple(x) for x in C3])

    # STEP 7
    print("\nSTEP 7: COUNT SUPPORT FOR C3")
    for itemset in C3:
        print(tuple(itemset), ":", get_support(itemset))

    # STEP 8
    L3 = []
    print("\nSTEP 8: FREQUENT 3-ITEMSETS (L3)")
    for itemset in C3:
        support = get_support(itemset)
        if support >= min_support:
            L3.append(itemset)
            print(tuple(itemset), ":", support)

    # STEP 9
    C4 = generate_candidates(L3, 4)
    print("\nSTEP 9: GENERATE C4")
    print([tuple(x) for x in C4])

    # STEP 10
    print("\nSTEP 10: COUNT SUPPORT FOR C4")
    for itemset in C4:
        print(tuple(itemset), ":", get_support(itemset))

    # STEP 11
    L4 = []
    print("\nSTEP 11: FREQUENT 4-ITEMSETS (L4)")
    for itemset in C4:
        support = get_support(itemset)
        if support >= min_support:
            L4.append(itemset)
            print(tuple(itemset), ":", support)

    # ASSOCIATION RULES
    print("\nASSOCIATION RULES (confidence >= 60%)")

    all_frequent = L2 + L3 + L4

    for itemset in all_frequent:
        subsets = get_subsets(itemset)

        for left in subsets:
            right = []
            for item in itemset:
                if item not in left:
                    right.append(item)

            support_itemset = get_support(itemset)
            support_left = get_support(left)

            if support_left != 0:
                confidence = support_itemset / support_left

                if confidence >= min_confidence:
                    print(tuple(left), "->", tuple(right),
                          "Confidence:", round(confidence, 2))