import random
import time
import sys

# Increase recursion limit for Quick Sort
sys.setrecursionlimit(20000)

# -----------------------------
# Insertion Sort
# -----------------------------
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# -----------------------------
# Merge Sort
# -----------------------------
def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


# -----------------------------
# Quick Sort
# -----------------------------
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)

        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

    return arr


# -----------------------------
# Timing Function
# -----------------------------
def measure_time(sort_func, arr, quick=False):
    copied = arr.copy()

    start = time.perf_counter()

    if quick:
        sort_func(copied, 0, len(copied) - 1)
    else:
        sort_func(copied)

    end = time.perf_counter()

    return (end - start) * 1000


# -----------------------------
# Dataset Generator
# -----------------------------
def generate_datasets(size):
    random.seed(42)

    random_list = [random.randint(1, 100000) for _ in range(size)]

    sorted_list = list(range(size))

    reverse_list = list(range(size, 0, -1))

    return random_list, sorted_list, reverse_list


# -----------------------------
# Correctness Check
# -----------------------------
def correctness_check():
    sample = [5, 2, 9, 1, 5, 6]

    print("Original:", sample)

    print("Insertion Sort:",
          insertion_sort(sample.copy()))

    print("Merge Sort:",
          merge_sort(sample.copy()))

    quick_arr = sample.copy()
    quick_sort(quick_arr, 0, len(quick_arr) - 1)

    print("Quick Sort:", quick_arr)


# -----------------------------
# Main Experiment
# -----------------------------
def run_experiments():
    sizes = [1000, 5000, 10000]

    print("\nSORTING PERFORMANCE ANALYZER")
    print("=" * 60)

    for size in sizes:
        print(f"\nDATA SIZE: {size}")
        print("-" * 60)

        random_list, sorted_list, reverse_list = generate_datasets(size)

        datasets = {
            "Random": random_list,
            "Sorted": sorted_list,
            "Reverse": reverse_list
        }

        for dtype, data in datasets.items():

            insertion_time = measure_time(
                insertion_sort,
                data
            )

            merge_time = measure_time(
                merge_sort,
                data
            )

            quick_time = measure_time(
                quick_sort,
                data,
                quick=True
            )

            print(f"\nInput Type: {dtype}")
            print(f"Insertion Sort: {insertion_time:.2f} ms")
            print(f"Merge Sort: {merge_time:.2f} ms")
            print(f"Quick Sort: {quick_time:.2f} ms")


# -----------------------------
# Driver Code
# -----------------------------
if __name__ == "__main__":

    print("CORRECTNESS CHECK")
    print("=" * 60)

    correctness_check()

    run_experiments()