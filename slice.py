# A program that slices a string into smaller parts of a specified size.

# string provide: CRYPTOGRAPHY
s = "CRYPTOGRAPHY"

# Question 1: Length of the string provided
print(len(s))

# Question 2: perform complete negative slicing of the string.
print(s[-1])
print(s[-2])
print(s[-3])
print(s[-4])
print(s[-5])
print(s[-6])
print(s[-8])
print(s[-9])
print(s[-10])
print(s[-11])
print(s[-12])

# Question 3:  Slice the string from index 3 and stop at index 7 using step 2
print(s[3:7:2])

# Question 4: Slice the string from index 2 and stop at the last index using step 3
print(s[2:12:3])

# Question 5: Slice the string from index 0 and stop at the last index using step 2
print(s[0:12:2])

# Question 6: using string slicing technique, reverse the string.
print(s[::-1])

