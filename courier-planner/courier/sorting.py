"""Phase 2: Parcel sorting.

Merge Sort is used (O(n log n) in best/avg/worst case, and stable).
Insertion Sort is included only so Phase 4 can compare runtimes.
Parcels are ordered by: earliest deadline first, then highest priority first.
"""


def _key(parcel):
    return (parcel.deadline, -parcel.priority)


def merge_sort(items, key=_key):
    """Return a new list sorted with Merge Sort. Time O(n log n), space O(n)."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)
    return _merge(left, right, key)


def _merge(left, right, key):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):   # <= keeps the sort stable
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def insertion_sort(items, key=_key):
    """Baseline O(n^2) sort, used only for comparison in benchmarks."""
    arr = list(items)
    for i in range(1, len(arr)):
        cur = arr[i]
        j = i - 1
        while j >= 0 and key(arr[j]) > key(cur):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = cur
    return arr
