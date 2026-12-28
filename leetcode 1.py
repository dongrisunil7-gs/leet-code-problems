# 1.Two Sum
#  Find the indices of the two numbers that add up to the target.
nums = [2, 7, 11, 15]
target = 9
for i in range(len(nums)):
    for k in range(i+1,len(nums)):

         if nums[i]+ nums[k]== target:
             print("indices:",i,k)
         elif nums[i]+nums[k] !=target:
             print("continue")
         else:
             print("no match found")



# 2.Check whether two strings use exactly the same letters.
str1 = "listen"
str2 = "silent"

if len(str1) != len(str2):
    print("Not Anagram")

elif sorted(str1) == sorted(str2):
    print("Anagram")

else:
    print("Not Anagram")

# 3.Find the index of the first letter that occurs only once, or -1.
s = "leetcode"

for i in range(len(s)):
    if s.count(s[i]) == 1:
        print(i)
        break

    elif s.count(s[i]) > 1:
        continue

else:
    print(-1)
# 4.Find the one number from 0 to n that is absent from the array.

nums = [3, 0, 1]
n = len(nums)

for i in range(n + 1):

    if i not in nums:
        print(i)
        break

    elif i in nums:
        continue

else:
    print(-1)

# Shift the array right by k places, wrapping around.
nums = [1, 2, 3, 4, 5, 6, 7]
k = 3

n = len(nums)

if k == 0:
    print(nums)

elif k >= n:
    k = k % n
    nums = nums[-k:] + nums[:-k]
    print(nums)

else:
    nums = nums[-k:] + nums[:-k]
    print(nums)
# Find the first index of k in a sorted array, or -1.
nums = [1, 2, 2, 2, 3, 4, 5]
k = 2

for i in range(len(nums)):

    if nums[i] == k:
        print(i)
        break

    elif nums[i] < k:
        continue

    else:
        print(-1)
        break

else:
    print(-1)



























































# 9. Power of Two 
# Check whether n is a power of two.

n=2
power=8

print(n ** 8)

n=2
power=8
result=1
for i in range(power):
    result=result * n
print(result)



# # 10 .Prime Number Check 
# #    Check whether n is prime

n=3
count=0
if n <=1:
    print("not prime number")
else:
    for i in range(1, n +1):
        if n % i == 0:
         count = count + 1
if count == 2:
    print("prime number")
elif count>2:
    print("not a prime number")
else:
    print("not a prime number")

n = 7
count = 0

if n <= 1:
    print("Not a prime number")

else:
    for i in range(1, n + 1):
        if n % i == 0:
            count = count + 1

    if count == 2:
        print("Prime number")

    elif count > 2:
        print("Not a prime number")

    else:
        print("Not a prime number")



#13. Remove Duplicates from Sorted Array
#  Keep each value once, in place, and return the count of unique values.

nums=[1,1,2,2,3,34,5,5]
k=1
for i in range(1,len(nums)):
    if nums[i]!=nums[k-1]:
        nums[k]=nums[i]
        k=k+1
print("unique count:",k)
print("unique elements:",nums[:k])

# i checks each element
# k keeps track of position where the next next unique element should be placed
# if nums[i]!=nums[k-1]: this checks whether the current element is different from last unique element
# if different : it stores
# if same : it skips
