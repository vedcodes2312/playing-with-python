import array as arr

demo_arr = arr.array('i', [1, 2, 3, 4, 5])

print("the new created array is : ", end="")
for i in range(0, 5):
    print(demo_arr[i], end=" ")
print()

# operations on array

print("accessing element of array")
print("accessing element at index 2 : ", demo_arr[2])
print("accessing element at index 4 : ", demo_arr[4])
print("accessing element at index 0 : ", demo_arr[0])
print("accessing element at index 3 : ", demo_arr[3])
print("accessing element at index 1 : ", demo_arr[1])
print()

# more operations on array push pop 
print("array after push and pop operations")
demo_arr.append(6)
demo_arr.append(7)
demo_arr.append(8)

print("the new created array is : ", end="")
for i in range(0, 8):
    print(demo_arr[i], end=" ")
print()

demo_arr.pop()


print("the new created array is : ", end="")

for i in range(0, 7):
    print(demo_arr[i], end=" ")
print()

