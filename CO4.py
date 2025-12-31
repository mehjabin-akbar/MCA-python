#1.Design a class student with attributies name,rollno,marks. write methods to dispaly the values update the  marks and display?
'''
class Student:
	def __init__(self, name,rolno,mrk):
		self.name=name    #self constructor is used to initilize all attribute
		self.rolno=rolno
		self.mrk=mrk
				
	def display(self):
		print("Name: ",self.name)
		print("Roll-No: ",self.rolno)
		print("Marks: ",self.mrk)
		
	def update(self,newmrk):
		self.mrk=newmrk
		
		
 # Main 
name=input("\nEnter student name: ")
rolno=input("Enter student rollno: ")
mrk=int(input("Enter student marks: "))
s1=Student(name,rolno,mrk)  
 #display the initial details
print("\n Student Details:")
s1.display()
 #Update marks
newmrk=int(input("\nEnter newmarks to update: "))
s1.update(newmrk)
 #display updated details
print("\n Updated Student Details:")
s1.display()

##OUTPUT
enter student name: hiba 
enter student rollno: s123
enter student marks: 89
Name:  hiba 
Roll-No:  s123
Marks:  89

enter newmarks to update: 90
Name:  hiba 
Roll-No:  s123
Marks:  90
'''

#2.create clss student with attribute name and marks of 2 sub out of 100 calculate total marks and display it

class Student:
	def __init__(self, name,mrk1, mrk2):
		self.name=name
		self.mrk1=mrk1
		self.mrk2=mrk2
	def total(self):
		return self.mrk1+self.mrk2
		
	def display(self):
		print("\nName: ",self.name)
		print("Mark1:",self.mrk1)
		print("Mark2: ",self.mrk2)
	
#main
name=input("Enter the name of sudent: ")
mrk1=int(input("Enter the mark of 1st sub:"))
mrk2=int(input("Enter the mark of 2nd sub:"))
s=Student(name,mrk1,mrk2)#object creation
print("Details of student:")
s.display()
print("Total mark: ",s.total())
'''
##OUTPUT
Enter the name of sudent: hiba
Enter the mark of 1st sub:89
Enter the mark of 2nd sub:90

Name:  hiba
Mark1: 89
Mark2:  90
Total mark:  179
'''
