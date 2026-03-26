import time
import random


# =============================================
# 방법 1: O(n^2) - 이중 반복문으로 하나하나 비교
# =============================================
def count_distinct_n2(arr):
    n = len(arr)
    count = 0

    for i in range(n):
        # i번째 원소가 처음 나온 값인지 확인
        found = False
        for j in range(i):
            if arr[i] == arr[j]:
                found = True  # 앞에서 이미 나온 값이면 중복
                break
        if found == False:
            count = count + 1  # 처음 나온 값이면 개수 증가

    return count


# =============================================
# 방법 2: O(n log n) - 정렬 후 옆끼리 비교
# =============================================
def count_distinct_nlogn(arr):
    n = len(arr)
    if n == 0:
        return 0

    # 원본 리스트를 바꾸지 않기 위해 복사 후 정렬
    sorted_arr = sorted(arr)

    # 정렬하면 같은 값끼리 붙으니까 첫 번째 값은 무조건 새로운 값
    count = 1

    for i in range(1, n):
        # 바로 앞의 값과 다르면 새로운 값
        if sorted_arr[i] != sorted_arr[i - 1]:
            count = count + 1

    return count


# =============================================
# 방법 3: O(n) - 딕셔너리로 본 적 있는 값 기록
# =============================================
def count_distinct_n(arr):
    seen = {}  # 이미 본 값을 기록하는 딕셔너리
    count = 0

    for i in range(len(arr)):
        if arr[i] not in seen:
            seen[arr[i]] = True  # 처음 보는 값이면 기록
            count = count + 1

    return count


# =============================================
# 검증: 예제로 3가지 방법이 같은 결과를 내는지 확인
# =============================================
print("=== 정확성 검증 ===")
test = [4, 1, 2, 4, 1, 1, 3, 2]

result1 = count_distinct_n2(test)
result2 = count_distinct_nlogn(test)
result3 = count_distinct_n(test)

print("입력:", test)
print("O(n^2) 결과:", result1)
print("O(n log n) 결과:", result2)
print("O(n) 결과:", result3)
print()


# =============================================
# 성능 비교: n을 늘려가며 실행 시간 측정
# =============================================
print("=== 성능 비교 ===")
sizes = [100, 1000, 5000, 10000, 50000, 100000]

for n in sizes:
    # 1~n 범위의 랜덤 리스트 생성
    arr = []
    for i in range(n):
        arr.append(random.randint(-n, n))

    print("n =", n)

    # 방법 1: O(n^2) - n이 50000 넘으면 너무 오래 걸려서 건너뜀
    if n <= 50000:
        start = time.process_time()
        count1 = count_distinct_n2(arr)
        end = time.process_time()
        time1 = end - start
        print("  O(n^2)    :", round(time1, 6), "초")
    else:
        print("  O(n^2)    : 생략 (너무 오래 걸림)")

    # 방법 2: O(n log n)
    start = time.process_time()
    count2 = count_distinct_nlogn(arr)
    end = time.process_time()
    time2 = end - start
    print("  O(n log n):", round(time2, 6), "초")

    # 방법 3: O(n)
    start = time.process_time()
    count3 = count_distinct_n(arr)
    end = time.process_time()
    time3 = end - start
    print("  O(n)      :", round(time3, 6), "초")

    print()
