"""
서로 다른 값의 개수를 세는 3가지 알고리즘 구현 및 성능 비교
- set() 사용 금지, 직접 구현
"""

import time
import random


# ① O(n²) — 각 원소마다 앞에 같은 값이 있는지 하나하나 비교
def count_distinct_n2(arr):
    count = 0
    for i in range(len(arr)):
        is_duplicate = False
        for j in range(i):
            if arr[i] == arr[j]:
                is_duplicate = True
                break
        if not is_duplicate:
            count += 1
    return count


# ② O(n log n) — 정렬 후 인접 원소 비교
def count_distinct_nlogn(arr):
    if not arr:
        return 0
    sorted_arr = sorted(arr)
    count = 1
    for i in range(1, len(sorted_arr)):
        if sorted_arr[i] != sorted_arr[i - 1]:
            count += 1
    return count


# ③ O(n) — dict를 사용하여 본 적 있는 값 기록
def count_distinct_n(arr):
    seen = {}
    count = 0
    for val in arr:
        if val not in seen:
            seen[val] = True
            count += 1
    return count


# 정확성 검증
def verify():
    test = [4, 1, 2, 4, 1, 1, 3, 2]
    results = (
        count_distinct_n2(test),
        count_distinct_nlogn(test),
        count_distinct_n(test),
    )
    assert all(r == 4 for r in results), f"검증 실패: {results}"
    print(f"검증 통과: {test} → 서로 다른 값 {results[0]}개\n")


# 성능 측정
def benchmark(func, arr):
    start = time.process_time()
    result = func(arr)
    elapsed = time.process_time() - start
    return result, elapsed


def main():
    verify()

    sizes = [100, 1000, 5000, 10000, 50000, 100000]
    algorithms = [
        ("O(n²)    ", count_distinct_n2),
        ("O(n log n)", count_distinct_nlogn),
        ("O(n)     ", count_distinct_n),
    ]

    print(f"{'n':>8} | {'O(n²)':>12} | {'O(n log n)':>12} | {'O(n)':>12}")
    print("-" * 55)

    for n in sizes:
        arr = [random.randint(1, n) for _ in range(n)]
        times = []

        for name, func in algorithms:
            # n² 알고리즘은 n이 클 때 너무 느리므로 건너뜀
            if func == count_distinct_n2 and n > 50000:
                times.append(None)
                continue
            _, elapsed = benchmark(func, arr)
            times.append(elapsed)

        row = f"{n:>8} |"
        for t in times:
            if t is None:
                row += f"{'skip':>12} |"
            else:
                row += f"{t:>11.6f}s |"
        print(row)

    print("\n※ O(n²)는 n이 커지면 극적으로 느려지고, O(n)이 가장 빠릅니다.")


if __name__ == "__main__":
    main()
