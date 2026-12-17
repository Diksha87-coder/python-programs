
queue = []

n = int(input("Enter number of elements: "))

for i in range(n):
    num = int(input("Enter element: "))
    queue.append(num)

print("Queue:", queue)

queue.append(50)
print("After Insertion:", queue)

queue.pop(0)
print("After Deletion:", queue)
