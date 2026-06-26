# name = input("Enter your name: ")
# age = int(input("Enter your age: "))

# mark1 = float(input("Enter marks for Subject 1: "))
# mark2 = float(input("Enter marks for Subject 2: "))
# mark3 = float(input("Enter marks for Subject 3: "))
# total = mark1 + mark2 + mark3
# percentage = (total / 300) * 100

# print(name," secured ",percentage"% marks")

# age=int(input("Enter the age: "))

# if(age<=17):
#     print("Non Adult")
# elif(18<=age<=59):
#     print("Adult")
# elif(60<=age<=79):
#     print("Senior")
# elif(age>=80):
#     print("Super senior")
# else:
#     print("Invalid input")
# a=('5'+'5')
# print(type(a))
# set1={1,2,3}
# set1.add(10)
# set1.add('hi')
# print(set1)
# dict1={'name':'Sharath', 'age':21}
# dict1['age']=22
# dict1.update({'marks':98})
# print(dict1)
# print(int(58.8))

# print('Hello'+" "+'World')
# set1={0,True,False,1}
# print(set1)
# language="Python"
# version=3.13
# result=language+str(version)
# print(result)
# list1=[5,3,4,7,6,2]
# i=0
# for num in list1:
#     if(list1[i]%2==0):
#         print(num)
#     i+=1

# nums = [5, 7, 2, 0, 9, 3, 4]
# target = 10

# for i in range(len(nums)):
#     for j in range(1, len(nums)):
#         if nums[i] + nums[j] == target:
#             print("Target found!")
#             print("Indices:", i, "and", j)
#             print(nums[i], "+", nums[j], "=", target)
#             break
#     else:
#         print("Not found")  

# x = [5, 7, 2, 7, 2, 5, 1, 1, 3, 2, 1, 3]
# output = list(dict.fromkeys(x))
# print("Output:", output)

# Note: Binary search requires the list to be sorted.
l1 = [2, 6, 9, 12, 3, 7]
l1.sort()  # Sorted: [2, 3, 6, 7, 9, 12]

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

target_val = 3
index = binary_search(l1, target_val)

print("Sorted list:", l1)
print(f"Element {target_val} found at index: {index}")

