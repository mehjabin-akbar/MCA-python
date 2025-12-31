
# 1. 1.	Write a program to convert temperature in Celsius scale to Fahrenheit scale. F = (9/5) * C + 32 where F is the temperature in Fahrenheit and C is the temperature in Celsius scale
c=int(input("enter the temperature in celsius: "))
f= (9/5)*c+32
print("Temperature in Fahrenheit: ",f,"\n")


# 2.Write a program to find the area and circumference of a circle. Use math module.Circumference=2*pi*r Area=pi*r*r where r is the radius of the circle given as input
import math
r=int(input("Enter the radius: "))
cirum=2*math.pi*r
area= math.pi*r*r
print(f"Area of Circle: {area:.2f}")
print(f"Circumference of Circle: {cirum:.2f}\n")

# 3.	Display future leap years from current year to a final year entered by user.
year = int(input("Enter the current year: "))
fyear = int(input("Enter the future year: "))

if year >= fyear:
        print("Invalid data")
else:
        print("Leap years till", fyear)
        for i in range(year, fyear + 1):
                if (i % 4 == 0 and i % 100 != 0) or (i % 400 == 0):
                        print(i)

#4.	Consider the list [12, 45, 7, 34, 27, 52, 20].
    # a.Find the sum of elements in the list using sum().
    # b.Display the largest and smallest element in the list using max() and min() .
    # c.Sort the list using sorted().
list=[12, 45, 7, 34, 27, 52, 20]
print("Sum of list: ",sum(list))
print("Largest element of the list:",max(list),"\n Smallest element in the list :",min(list))
print("Sorted list: ",sorted(list))
        
# 5.	Create a list of colours from comma-separated colour names entered by user. Display first and last colours. Create another list of colours. Display all colours from color-list1 not contained in color-list2.
color=input("Enetr the list of color: ").split(",")
print("colour list 1: ",color)
print("\n last element in the list:",color[-1])
print("\n First element in the list:",color[0])
color2=input("\n Enetr the list 2 of color: ").split(",")
print("colour list 2: ",color2)
diff=list(set(color)-set(color2))
print("the Difference of the color list1 and 2 :",diff)
        
# 6.Enter 2 lists of integers. Check (a) Whether lists are of same length (b) Whether list sums to same value (c) Whether any value occur in both
list1=input("Enetr the List 1:").split(",")
list1=[int(i) for i in list1]
print("List1: ",list1)
list2=input("\nEnter the List 2:").split(",")
list2=[int(x) for x in list2]
print("List2: ",list2)

if len(list1)==len(list2):
        print("\nList1 and List2 is of same length",len(list1))
else:
        print("\nnot of same length- \nList1 length:",len(list1)," List2 length:",len(list2))

if sum(list1)==sum(list2):
        print("\nsum of List1 and List2 is same",sum(list1))
else:
        print("\nsum of List1 :",sum(list1), " and List2:",sum(list2)," is not same")
        
set1=set(list1)
set2=set(list2)
common=set1.intersection(set2)
if common:
        print("\nCommon elements in both lists are: ",common) 
else:
        print("\nNo common elements in both lists")
    
# 7.Store a list of first names. Display the number of elements in the list. Count the occurrences of ‘a’ within the list.
name=input("Enter the names : ").split(",")
print("List of names: ",name)
print("Number of elements in the list: ",len(name))
count=0
for i in name:
        count+=i.lower().count('a')
print("Occurrences of 'a' in the list: ",count)
        
# 8.	Create a dictionary of 5 student names with their marks. “Anu": 85, "Ravi": 90, "Minu": 75, "Sara": 88, "Tom": 94
    # a.	Display the dictionary	
    # b.	Access the value of the key Sara 	 	
    # c.	Add a new student "Kiran": 80 to the dictionary and update "Minu"’s marks to 82. 	
    # d.	Delete "Tom" from the dictionary. 	
    # e.	Display 	the names of all students in the dictionary. 	
    # f.	Print 	all keys and values separately. 		
    # g.	Sort 	the dictionary by values in ascending order 	
    # h.	Sort 	the dictionary by keys in ascending order	
    # i.	Display the student with highest marks.
    # j.	Create another dictionary “Anusha": 85, "Navin": 70, "Libin": 75. Merge the two dictionaries
students={"Anu": 85, "Ravi": 90, "Minu": 75, "Sara": 88, "Tom": 94}
# a.    Display the dictionary	
print("a.Student Marks Dictionary: ",students)
# b.    Access the value of the key Sara
print("\nb.Sara's Marks:", students["Sara"])
# c.    Add a new student "Kiran": 80 to the dictionary and update "Minu"’s marks to 82.
students["Kiran"]=80
students["Minu"]=82 
print("\nc.Updated Student Marks Dictionary: ",students)
# d.    Delete "Tom" from the dictionary.
del students["Tom"]     
print("\nd.Student Marks Dictionary after deleting Tom: ",students)
# e.    Display the names of all students in the dictionary.
print("\ne.Names of all students: ",students.keys())
# f.    Print all keys and values separately.
print("\nf.Keys: ",students.keys())
print(" Values: ",students.values())
# g.    Sort the dictionary by values in ascending order            
sorted_values=dict(sorted(students.items(),key=lambda item:item[1]))
print("\ng.Dictionary sorted by values: ",sorted_values)
# h.    Sort the dictionary by keys in ascending order
sorted_keys=dict(sorted(students.items()))
print("\nh.Dictionary sorted by keys: ",sorted_keys)    
# i.    Display the student with highest marks.
top_student=max(students,key=students.get)
print("\ni.Student with highest marks: ",top_student,students[top_student])
# j.	Create another dictionary “Anusha": 85, "Navin": 70, "Libin": 75. Merge the two dictionaries
students2={"Anusha": 85, "Navin": 70, "Libin": 75}
students.update(students2)
print("\nj.Merged Student Marks Dictionary: ",students)

# 9.	Accept a filename from the user and print the extension of the filename.
filename=input("Enter the filename with extension: ")
extention=filename.split(".")[-1]
print("The extention of thefilename is: ",extention)

# 10.	 Count the occurrences of each word in a line of text.
text=input("Enter the line of text: ")
words=text.split()
word_count={}
for word in words:
        word=word.lower()
        if word in word_count:
                word_count[word]+=1
        else:
                word_count[word]=1
print("Word occurrences: ")
for word, count in word_count.items():  
        print(f"{word}: {count}")   
    
#11.	Prompt the user for a list of integers. For all values greater than 100, store   ‘over’ instead.
num=input("Enter a list of integers: ").split(",")
num=[int(i) for i in num]
result=[]
for n in num:
        if n>100:
                result.append('over')
        else:
                result.append(n)
print("\nModified list: ",result)
                
# 12.	Create a list of first names accepted from the user. Display the names in reverse order. Display the longest name.
names=input("Enter the list of names: ").split(",")
print("Names of List: ",names)
print("\nNames in reverse order: ",names[::-1])  #reverse the list using slicing
longest_name=max(names,key=len)     #find the longest name using max() with key as length of string
print("\nLogent name in the list: ",longest_name)
                
# 13.	Get a string from an input string where all occurrences of first character replaced with ‘$’, except first character. [eg: onion -> oni$n]
string=input("Enter the string: ")
first_char=string[0]
updated_string=first_char+string[1:].replace(first_char,'$')
print("Modified String: ",updated_string)

# 14.	Create a string from given string where first and last characters exchanged. [eg: python -> nythop]
string=input("Enter the string: ")
modified_str=string[-1]+string[1:-1]+string[0]   
print("Modified String: ",modified_str)
                
# 15. From a list of integers, create a list removing even numbers.
nums=input("Enter the interges: ").split(",")
nums=[(i) for i in nums ]
odd_nums=[]
for n in nums:
    if int(n)%2!=0:
        odd_nums.append(int(n)) 
print("List after removing even numbers: ",odd_nums)
