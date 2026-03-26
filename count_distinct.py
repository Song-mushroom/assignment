import random
import time

# n 입력 받기
n = int(input("n 값을 입력하세요: "))

# [-n, n] 범위의 정수 n개를 랜덤으로 만들어 리스트 A에 저장
A = []
for i in range(n):
    A.append(random.randint(-n, n))

print("A의 앞 10개:", A[:10])
print()

# =============================================
# 방법 1: O(n^2) - 하나씩 앞에 같은 값이 있는지 확인
# =============================================
before = time.process_time()

count1 = 0
for i in range(n):
    is_duplicate = False
    for j in range(i):
        if A[i] == A[j]:
            is_duplicate = True
            break
    if is_duplicate == False:
        count1 = count1 + 1

after = time.process_time()
time1 = after - before
print("방법1 O(n^2)     결과:", count1, "개, 시간:", round(time1, 6), "초")

# =============================================
# 방법 2: O(n log n) - 정렬한 다음 옆끼리 비교
# =============================================
before = time.process_time()

sorted_A = sorted(A)
count2 = 1
for i in range(1, n):
    if sorted_A[i] != sorted_A[i - 1]:
        count2 = count2 + 1

after = time.process_time()
time2 = after - before
print("방법2 O(n log n) 결과:", count2, "개, 시간:", round(time2, 6), "초")

# =============================================
# 방법 3: O(n) - 딕셔너리에 값을 넣어서 중복 제거
# =============================================
before = time.process_time()

d = {}
for i in range(n):
    d[A[i]] = True

count3 = len(d)

after = time.process_time()
time3 = after - before
print("방법3 O(n) dict  결과:", count3, "개, 시간:", round(time3, 6), "초")
