# Find biggest and smallest of 3 numbers entered. Use if structure.
        # n1=int(input("Enter the number 1: "))
        # n2=int(input("Enter the number 2: "))
        # n3=int(input("Enter the number 3: "))
        # if n1>=n2 and n1>=n3:
        #     print(n1," is the biggest number")
        #     if n2<=n3:
        #         print(n2," is the smallest number")
        #     else:
        #         print(n3," is smallest number")
        # elif n2>=n1 and n2>=n3:
        #     print(n2, "is the biggest number")
        #     if n1<=n3:
        #         print(n1," is the smallest number")
        #     else:
        #         print(n3," is smallest number")
        # else:
        #     print(n3, "is the biggest number")
        #     if n1<=n2:
        #         print(n1," is the smallest number")
        #     else:
        #         print(n2," is smallest number")
        
# 2.Generate first n numbers in the Fibonacci series using a user defined function.
        # num1=0
        # num2=1
        # n=int(input("Enter the number of terms to be generated in fibonacci series: "))
        # for i in range(1, n+1):
        #     print(num1, end=' ')
        #     n=num1+num2
        #     num1=num2
        #     num2=n
        # print()
        
# 3.Program to find the factorial of a number using recursion.
        # def factorial(n):
        #     if n==0 or n==1:
        #         return 1
        #     else:
        #         return n*factorial(n-1)
            
        # num=int(input("Enter the number to find factorial: "))
        # result=factorial(num)
        # print("Factorial of ",num," is ",result)
        
# 4. Display the given pyramid with step number accepted from user.
    # Eg: N=4
    # 1
    # 2 4
    # 3 6 9
    # 4 8 12 16
        # n=int(input("Enter the nuumber of steps: "))
        # for i in range(1,n+1):
        #         for j in range(1,i+1):
        #                 print(i*j, end=' ')
        #         print()
        
# 5.Count the occurrence of characters (character frequency) in a string.
        # string=input("Enter the string: ")
        # char_count={}
        # for char in string:
        #         if char in char_count:
        #                 char_count[char]+=1
        #         else:
        #                 char_count[char]=1
        # print("Character frequency: ")
        # for char, count in char_count.items():
        #         print(char,':',count)  
        
# 6.	Add ‘ing’ at the end of a given string. If it already ends with ‘ing’, then add ‘ly’ 
        # string=input("Enter the string: ")
        # if len(string)>=3:
        #         if string.endswith("ing"):
        #                 modify=string+"ly"
        #         else:
        #                 modify=string+"ing"
        # else:
        #         modify=string
        # print("Modified String: ",modify)
        
# 7.	Accept a list of words and return length of longest word.
        # # Function to find longest word
        # def longest_word(words):
        #     longest = ""  # variable to store longest word
            
        #     for word in words:
        #         if len(word) > len(longest):   # decision statement
        #             longest = word
            
        #     return longest


        # # Main program
        # words = input("Enter words separated by space: ").split(",")

        # result = longest_word(words)

        # print("Longest word:", result)
        # print("Length of longest word:", len(result))
        
# 8.	Construct following pattern using nested loop
    # *
    # * *
    # * * *
    # * * * *
    # * * * * *
    # * * * *
    # * * *
    # * *
    # *
        # n=int(input("Enter the number of rows: "))   #number of rows for the upper half
        # #  Print the upper half of the pattern
        # for i in range(1,n+1):   #number of rows for the upper half
        #         for j in range(1,i+1):   #columns
        #                 print("*", end=' ')
        #         print()
        # #  Print the lower half of the pattern
        # for i in range(n-1,0,-1):   #number of rows for the lower half
        #         for j in range(1,i+1):  #columns
        #                 print("*", end=' ')
        #         print()  #new line
        
# 9.	Write lambda functions to find area of square, rectangle and triangle.
        # # Input from user
        # side = float(input("Enter side of square: "))
        # length = float(input("\nEnter length of rectangle: "))
        # breadth = float(input("Enter breadth of rectangle: "))
        # base = float(input("\nEnter base of triangle: "))
        # height = float(input("Enter height of triangle: "))

        # # Lambda functions for area calculations
        # square_area = lambda side: side * side
        # rectangle_area = lambda length, breadth: length * breadth
        # triangle_area = lambda base, height: 0.5 * base * height

        # # Display results
        # print("\nArea of Square:", square_area(side))
        # print("Area of Rectangle:", rectangle_area(length, breadth))
        # print("Area of Triangle:", triangle_area(base, height))
        
# 10.	Use List comprehensions:
    # (a) Generate positive list of numbers from a given list of integers
    # (b) Square of N numbers
    # (c) Form a list of vowels selected from a given word
    # (d) List ordinal value of each element of a word (Hint: use ord() to get ordinal values)
    
# (a) Generate positive list of numbers from a given list of integers
# Taking input from user
numbers = input("Enter integers separated by spaces: ").split(",")
# Convert input strings to integers
numbers = [int(num) for num in numbers]
positive_list = []   # Empty list to store positive numbers
# Check each number
for x in numbers:
    if x > 0:                 # Decision checking if number is positive
        positive_list.append(x)  # Add positive number to list

# Display result
print("Positive numbers:", positive_list)


# (b) Square of N numbers
n = int(input("Enter N: "))

# Empty list to store squares
squares = []
# Loop from 1 to N
for i in range(1, n+1):
    squares.append(i * i)   # Calculate square and store
# Print final list
print("Squares:", squares)


# (c) Form a list of vowels selected from a given word
# Take input string from user
word = input("Enter a word: ")
# List of vowels
vowels = ['a', 'e', 'i', 'o', 'u']
# Empty list to store vowels found
vowel_list = []
# Loop through each character
for ch in word:
    if ch.lower() in vowels:   # Decision: check if vowel
        vowel_list.append(ch)  # Add vowel to list
# Display result
print("Vowels in the word:", vowel_list)



# (d) List ordinal value of each element of a word (Hint: use ord() to get ordinal values)
# Input a word
word = input("Enter a word: ")\
# Empty list to store ASCII values
ordinal = []
# Loop through each character
for ch in word:
    ordinal.append(ord(ch))  # Convert char to ASCII
# Print result
print("Ordinal values:", ordinal)






  
        