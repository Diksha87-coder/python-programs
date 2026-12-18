
from collections import deque

dq = deque()

n = int(input("Enter number of elements: "))

for i in range(n):
    num = int(input("Enter element: "))
    dq.append(num)

print("Deque:", dq)

dq.append(40)
print("Insert at Right:", dq)

dq.appendleft(5)
print("Insert at Left:", dq)

dq.pop()
print("Delete from Right:", dq)

dq.popleft()
print("Delete from Left:", dq)
