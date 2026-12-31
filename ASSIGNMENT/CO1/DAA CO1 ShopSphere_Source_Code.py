"""
ShopSphere assignment source code (Python 3).
Run this file with: python ShopSphere_Source_Code.py
"""

import math


# M1: Pairwise duplicate detection
def find_duplicates_pairwise(products):
    duplicates = []
    comparisons = 0
    for i in range(len(products) - 1):
        for j in range(i + 1, len(products)):
            comparisons += 1
            if (products[i]["title"] == products[j]["title"]
                    and products[i]["seller"] == products[j]["seller"]):
                duplicates.append(j)
    return duplicates, comparisons


# Improved M1: hash-based duplicate detection
def find_duplicates_hashing(products):
    seen = set()
    duplicates = []
    for index, product in enumerate(products):
        key = (product["title"], product["seller"])
        if key in seen:
            duplicates.append(index)
        else:
            seen.add(key)
    return duplicates


def m1_exact_comparisons(n):
    return n * (n - 1) // 2


# M2: Doubling-window API audit
def api_rate_limiter(requests):
    i = 1
    count = 0
    n = len(requests)
    while i < n:
        for j in range(i):
            _ = requests[j]       # basic operation: Audit(Request[j])
            count += 1
        i *= 2
    return count


def m2_exact_audits(n):
    if n <= 1:
        return 0
    k = (n - 1).bit_length() - 1
    return (2 ** (k + 1)) - 1


# M3 S1: Sequential search
def sequential_search(items, target):
    comparisons = 0
    for index, item in enumerate(items):
        comparisons += 1
        if item == target:
            return index, comparisons
    return -1, comparisons


# M3 S2: Iterative binary search (input must be sorted)
def binary_search(items, target):
    low = 0
    high = len(items) - 1
    comparisons = 0
    while low <= high:
        middle = (low + high) // 2
        comparisons += 1
        if items[middle] == target:
            return middle, comparisons
        elif target < items[middle]:
            high = middle - 1
        else:
            low = middle + 1
    return -1, comparisons


# M3 S2: Recursive binary search
def binary_search_recursive(items, target, low=0, high=None):
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1, 0

    middle = (low + high) // 2
    if items[middle] == target:
        return middle, 1

    if target < items[middle]:
        index, count = binary_search_recursive(
            items, target, low, middle - 1)
    else:
        index, count = binary_search_recursive(
            items, target, middle + 1, high)
    return index, count + 1


# M4 current recurrence: T(n) = 4T(n/2) + n; T(1) = 1
def m4_current_cost(n):
    if n <= 1:
        return 1
    return 4 * m4_current_cost(n // 2) + n


# M4 proposed recurrence: T(n) = 2T(n/2) + n; T(1) = 1
def m4_proposed_cost(n):
    if n <= 1:
        return 1
    return 2 * m4_proposed_cost(n // 2) + n


# M5 recurrence: T(n) = 2T(n/2) + n log2(n); T(1) = 1
def m5_cost(n):
    if n <= 1:
        return 1
    return 2 * m5_cost(n // 2) + n * math.log2(n)


# Separate report-generator operation count
def report_generator_operations(n):
    if n <= 0:
        raise ValueError("n must be positive")
    return 3 * n**2 + 10 * n * math.log2(n) + 50


if __name__ == "__main__":
    sample = [
        {"title": "Phone", "seller": "SellerA"},
        {"title": "Laptop", "seller": "SellerB"},
        {"title": "Phone", "seller": "SellerA"},
        {"title": "Tablet", "seller": "SellerC"},
    ]

    duplicates, comparisons = find_duplicates_pairwise(sample)
    print("M1 duplicate indexes:", duplicates)
    print("M1 comparisons:", comparisons)
    print("M1 comparisons at n=1,000,000:",
          m1_exact_comparisons(1_000_000))

    print("\nM2 audits at n=1,024:", m2_exact_audits(1024))
    print("M2 audits at n=1,000,000:", m2_exact_audits(1_000_000))

    numbers = [10, 20, 30, 40, 50, 60, 70]
    print("\nS1 sequential search:", sequential_search(numbers, 50))
    print("S2 binary search:", binary_search(numbers, 50))
    print("S2 recursive binary search:",
          binary_search_recursive(numbers, 50))

    print("\nM4 current recurrence, n=8:", m4_current_cost(8))
    print("M4 proposed recurrence, n=8:", m4_proposed_cost(8))
    print("M5 recurrence, n=8:", m5_cost(8))

    print("\nReport-generator operations at n=1,000,000:",
          f"{report_generator_operations(1_000_000):,.0f}")
