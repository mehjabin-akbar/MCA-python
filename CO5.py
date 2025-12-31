
'''
f=open("text.txt")
print(f.read())
f.close()
'''

'''
with open("text.txt") as f:
	print(f.read())
f.close()
'''
'''
with open("text.txt","a") as f:
	f.write("Now add this line")
with open("text.txt") as f:
	print(f.read())
f.close()
'''

#4.      Write a program to read specific columns of a CSV "comma separated values" file book with fields book number, title, author, price. Display specific columns, book number, title and price.
'''
import csv
with open("book.csv",mode="r") as f:
	csvr=csv.reader(f)
	print("contents of file are: ")
	for row in csvr:
		print (row)
	f.close()
	f=open("book.csv","r")
	col=csv.reader(f)
	print("The Specific Colums Are: ")
	for i in col:
		print(i[0],i[1],i[2],i[3])
	f.close()

#OUTPUT
contents of file are: 
['book number', 'title', 'author', 'price']
['bk021', 'Tom And Jerry', 'Adheem', '500']
['bk321', 'Harry Potter', 'JK Rowlling', '850']
['bk435', 'Good of Evil', 'Aflal', '800']
['bk523', 'Three Musquesters', 'Megha', '900']
['bk657', 'fairy Tales', 'Hiba', '450 ']
['tf564', 'hjgfjh', 'hgj', '890']
The Specific Colums Are: 
book number title author price
bk021 Tom And Jerry Adheem 500
bk321 Harry Potter JK Rowlling 850
bk435 Good of Evil Aflal 800
bk523 Three Musquesters Megha 900
bk657 fairy Tales Hiba 450 
tf564 hjgfjh hgj 890
'''

#1.      Write a program to create a file named student.txt and store student details such as roll number, name, and age.
'''
f=open("student.txt")
print(f.read())
f.close()

#OUTPUT
	*****************************************
	*	                                *
	*	Roll Number,name,age            *
	*	MCA01,Hiba ANsar,21             *
	*	MCA12,Sandhra Santhose,20       *
	*	MCA31,Megha P,22                *
	*	MCA21,Naiza C D,20              *
	*	MCA13,MAiza Mansoor,18          *
	*                                       *
	*****************************************
'''

#2.      Write a program to read a text file  line by line and store it into a list.
'''
with open("textfile.txt","r") as f:
	
	line=f.read()
list=line.splitlines()
print("The text : ",line)
print("The list : ",list)

#OUTPUT
The text :  Good Mornging
	    Hi Python
            Better 
            Good Luck

The list :  ['Good Mornging', 'Hi Python', 'Better ', 'Good Luck']
'''

#3.      Write a program to read each row from a CSV file with fields roll  number, name, age, course and display a list of strings.
'''
import csv
with open("student.csv") as f:
	print(f.read())
	csvr=csv.reader(f)
	for row in csvr :
		print (row)
		
#OUTPUT
Roll-number,name,age,course
120,hiba,21,MCA
142,megha,12,MBA
145,sandra,32,BBA
123,naiza,34,BCA
345,malu,36,BCom
'''

#5.      Using Regular Expression, search for a particular word (given as input) in a text file. Count the number of occurrences of the word in the file.
'''
import re
with open("word.txt","r") as f:
	txt=f.read()
	print(txt)
word=input("Enter the word to search: ")
occ=re.findall(word,txt,re.IGNORECASE)
count=len(occ)
print(occ)
print("The word ",word,"occures ",count, "times")

#OUTPUT
Python is great. python is powerful. I love PYTHON!


Enter the word to search: is
['is', 'is']
The word  is occures  2 times
'''
