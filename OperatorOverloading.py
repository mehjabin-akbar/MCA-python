#3. Create a Python class named Student with two data members representing marks in two subjects (out of 100).Define a method to display the total marks of a student.Use operator overloading (+) to add the total marks of two Student objects and display the combined total.  Accept marks as user input.
'''
	class Student:
		def __init__(self,m1,m2):
			self.m1=m1
			self.m2=m2
			
		def total(self):
			return self.m1 + self.m2
			
		#operator overloading for '+'
		def __add__(self,other):
			total1=self.total() 
			total2=other.total()
			return total1 + total2
		
	#main prg
	print("Enter the marks of 1st student")
	s1m1=int(input("Enter the mark for 1st subject: "))
	s1m2=int(input("Enter the mark for 2nd subject: "))

	print("\nEnter the marks of 2nd student")
	s2m1=int(input("Enter the mark for 1st subject: "))
	s2m2=int(input("Enter the mark for 2nd subject: "))

	s1=Student(s1m1,s1m2)  #object for 1st student
	s2=Student(s2m1,s2m2)  #object for  2nd student 

	#calculate individual totals
	print("Total marks of student 1: ",s1.total())
	print("Total marks of student 2: ",s2.total())

	#using overloaded '+' operator
	ctotal=s1+s2
	print("Combined total of both Students: ",ctotal)

##Output

	Enter the marks of 1st student
	Enter the mark for 1st subject: 89
	Enter the mark for 2nd subject: 79

	Enter the marks of 2nd student
	Enter the mark for 1st subject: 99
	Enter the mark for 2nd subject: 96
	Total marks of student 1:  168
	Total marks of student 2:  195
	Combined total of both Students:  363
'''


#4. Create a class Rectangle with attributes length and width. Overload < operator to compare area of two rectangles.
'''
class Rectangle:
	def __init__(self,l,b):
		self.l=l
		self.b=b
		
	def area(self):
		return self.l * self.b
		
	def __lt__(self,other):
		return self.area()<other.area()
		
#MAIN PRG
print("Details of 1st Rectangele")
l1=int(input("Enter the length of 1st rectangle: "))
w1=int(input("Enter the width of 1st rectangle: "))

print("\nDetails of 2st Rectangele")
l2=int(input("Enter the length of 2st rectangle: "))
w2=int(input("Enter the width of 1st rectangle: "))

#object creation
r1=Rectangle(l1,w1)
r2=Rectangle(l2,w2)

if r1<r2 :
	print("Area of Rectangle 1 is small ")
else:
	print("Area of Rectangle 2 is small")
	
##OUTRPUT
Details of 1st Rectangele
Enter the length of 1st rectangle: 3
Enter the width of 1st rectangle: 5

Details of 2st Rectangele
Enter the length of 2st rectangle: 4
Enter the width of 1st rectangle: 2
Area of Rectangle 1 is large
'''


#5. Create a Python program to demonstrate inheritance. Define a parent class Student that stores the name of a student and displays it using a method. Define a child class MCAStudent that inherits from Student and adds an additional data member for the semester. Use the super() function to call the parent class constructor. Display the student’s name and semester using appropriate methods. Accept the values through user input.

class Student:
	def __init__(self,name):
		self.name=name
		
	def display(self):
		print("Name =",self.name)
		
# child class inheriting from parent class
class MCAStudent(Student):
	def __init__(self,name,sem):
	# call parent class constructor using super
		super().__init__(name)  # using super to access name from parent 
		self.sem=sem
		
	def showdetail(self):
		self.display()
		print("Semester = ",self.sem)
		
# MAIN
name=input("Enter the Student name: ")
sem=input("Enter the semester : ")

# create object of child class
s=MCAStudent(name,sem)
print("Student details are :")
s.showdetail()

##OUTPUT
# Enter the Student name: Hiba
# Enter the semester : s1
# Student details are :
# Name = Hiba
# Semester =  s1

