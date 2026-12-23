## python lec 1
print("welcome to python programming")
print("B")
print("C")
print("A")
print("A" , "B" , "C")
print(100)
print(645476546+645764547)
print(4*85)
print(54/9)

print("hellow")
print("python")
name = "praksh kumar"
city = "ranchi"
collage = "haldia institute of technology"
print(name)
print(city)
print(collage)
school = "pgn"
school = "pw"
print(school)

#1. integer = int
#eg: 4,-4
#2. float = decimal number(also called double)
#eg: 4.5, -4.5
#3. string = str
#eg: "hello", "python"
#BOOLEAN = bool
#eg: True, False

name = "prakash kumar"
age = 20
price = 100.5
option = True
print(type(name))
print(type(age))
print(type(price))
print(type(option))

#1 arthmetic operators
a = 4
b = 5
print(a+b)
print(a-b)
print(a*b)  
print(a/b)
print(a%b) #remainder
print(a**b) #power

#2 rational operators
a = 50
b = 20
print(a==b) #(equal to)
print(a!=b) #(not equal to)
print(a>b) #(greater than)
print(a<b) #(less than)
print(a>=b) #(greater than or equal to)
print(a<=b) #(less than or equal to)

#3 ASSINGMENT OPERATOR
num = 10
num += 5 # num = num + 5
print("num:", num)
#same for -=, *=, /=, %=, **=, //=

#4 logical operators
print(not False)
print(not True)
val1 = True
val2 = False
print("and operator:", val1 and val2)
val3 = False
val4 = True
print("or operator:", val3 or val4)
#type conversion
a = int("12")
b = 5
print(a+b)
#@ input("enter your name:")
 #@print(type(value), value)
 #@name = input()
 #@age = input()
 #@school = input()

##python lec 2
#escape sequence
print("hello \npython")
#tab space
print("hello \tpython")
str1 = "prakash"
str2 = "kumar"
print(str1+str2)
#length of string
str1 = "prakash"
print(len(str1))

#indexing
str = "prakash"
ch = str[4]
print(ch)
str = "prakash"
print(str[0:4]) #slicing
print(str[-5:-1]) #slicing

#string fucntions
str = "prakash"
print(str.endswith("ash"))
print(str.startswith("pra"))
print(str.capitalize())
print(str.replace("kash","bhu"))
print(str.find("a"))
print(str.count("a"))

#conditional statements
#if-else-elif(syntax)
age = 40

if(age >=18):
    print("eligible to vote")
    
    light = "pink"
    if(light == "green"):
        print("go")
    elif(light == "red"):    
        print("stop")
    else:
        print("slow")    
            
marks =75
if(marks >= 90):
    print("gradeA")
elif(marks >=80):
    print("gradeB")
elif(marks >= 70):
    print("gradeC")
else:
    print("fail")         
       

##python lec 3
#list slicing
marks = [75, 80.9, 45.2, 69, 80.1, 92.04]
print(marks)
print(type(marks))          
print(marks[0])

student = ["prakash", "ranchi",87,"haldia"]
print(student[0])
student[0] = "aniket"
print(student)
print(student[0:2]) #slicing

#list methods
#list = [1,2,3]
#list.append(4) #adds one element at the end of the list[2,1,3,4]
#list.sort() #sorts the list in ascending order[1,2,3,]
#list.sort(reverse=True) #sorts the list in descending order[3,2,1] 
#list.reverse() #reverses the list[3,2,1]
#list.insert(index, element) #inserts an element at a specific index[1,2,3] -> list.insert(1, 5) -> [1,5,2,3]
#list.remove(1) #remove fist occurence of element[2,3,1]
#list.pop(idx) #remove element at idx

list = [8,9,6,7,4,5]
print(list.append(0))
print(list.sort())
print(list)
print(list.sort(reverse=True))
print(list)
list.insert(4,10)
print(list)

list = ["apple","banana","mango"]
print(list.sort(reverse=True))
print(list)

list = [1,2,3,4]
list.pop(2)
print(list)
tup = (2,3,6,8)
print(type(tup))
print(tup[0])
tup = (1,) #for tup use ,
print(tup)
print(type(tup))

#tuple methods
tup = (2,1,3,1)
#tup.index(el) #return index of fist occurence tup.index(1) is 1
#tup.count(el) #counts total occurence tup.count(1) is 2
print(tup.index(2))
print(tup.count(1))


##python lec 4

#dictionary & set
info = {
    "name" : "prakash",
    "cgpa" : 9.5,
    "learning" : "python",
}
print(info)
info["name"] = "prakash"
info["surname"] = "kumar"
print(info)
null_dic = {}
null_dic["name"] = "apnacollage"
print(null_dic)

#nested dictionaries
marks = {
    "name" : "prakash",
    "subjects" : {
        "maths" : 90,
        "physics" : 78, 
        "chemistry" : 89,
    }
}
print(marks)

#dic methods
#dic.keys() #returns all keys
#dic.values() #returns all values
#dic.items() #returns all key-value pairs
#dic.get(key) #returns value of key
#dic.update({key:value}) #updates the dictionary with new key-value pairs
print(marks.keys())
#*print(len(list(marks.keys)))
print(marks.values())
print(marks.items())
print(marks.get("name"))
new = {"cgpa": 9.5}
marks.update(new)
print(marks)

#set in python
collection = {1,2,5,9,"hellow","world"}
print(collection)
print(type(collection))
collectio = set() #empty set
print(type(collection))

#set methods
#set.add(el) #adds an element to the set
#set.remove(el) #removes an element from the set
#set.clear() #removes all elements from the set
#set.pop() #removes and returns an arbitrary element from the set
#set is mutabl but element of set is immutable
#set.union(set1, set2) #returns a new set with all elements from both sets
#set.intersection(set1, set2) #returns a new set with elements common to both sets
collection = set()
collection.add(1)
collection.add(4)
collection.add(9)
collection.remove(1)
print(collection)    
print(collection.clear())
collection = {"prakash","apnacollage","python"}

print(collection.pop())
set1 ={1,2,3}
set2 ={3,4,5}
print(set1.union(set2))
print(set1.intersection(set2))


##python lec 5
#loops
count = 1
while count <= 6:
    print("prakash")
    count += 1

#print number 1 to 5
i = 1
while i <= 5:
    print(i)
    i += 1
    
#question practice
#Q1. print number from 100 to 1
i = 100
while i >= 1:
    print(i)
    i -= 1
    
    #Q2. print table of 3
i = 1
while i <= 10:
    print(3*i)
    i += 1

#Q3. print square of number from 1 to 10
num =[1,4,9,16,25,36,49,64,81,100]
idx = 0
while idx < len(num):
    print(num[idx])
    idx += 1
    
    
num = (1,4,9,16,25,36,49,64,81,100)

x = 36

i = 0
while i < len(num):
    if(num[i] ==x):
        print("found")
    else:
        print("not found")
    i +=1
    
    #break & continue statement
i = 1
while i <= 5:
    print(i)
    if (i ==3):
        break
    i+=1
     
i = 1
while i <= 5:
    if(i == 3):
        i +=1
        continue
    print(i)
    i +=1            
    
num = [0,1,2,3,4,5]
for i in num:   
    print(i)
    
#Q1. print square of number from 1 to 10 using for loop
i = [1,4,9,16,25,36,49,64,81,100]
for value in i:
    print(value)
    
#Q2. search for number X in the tuple using for loop
 
x = 81
idx = 0
for value in i:
     if(value == x):
        print("found", idx)
        break
     idx += 1
     
#range() function
seq = range(10)

for i in seq:
    print(i)
    
#range(start, stop, step)
for i in range(19,199,19):
    print(i)   
    
#pass statement    
for i in range(5):
    pass
print("prakash")
        
        
        
##python lec 6
#function in python
a = 5
b = 6
sum = a+b
print(sum)

#func_name(parameter1, parameter2)
def calc_sum(a,b):
    sum = a+b
    print(sum)
    return sum
calc_sum(12, 17)

#create a function to find average of 3 numbers
def average(a,b,c):
    sum = (a+b+c)
    avg = sum/3
    print(avg)
    return avg
average(12, 17, 20)

#types of fucntion
#built-in function: print(), input(), len(), type()
#user-defined function: calc_sum(), average()
print("hello", end="$")
print("python")

def pro(a, b):
 print(a*b)
 return a*b

pro(16, 19)

#Q1. WAF to print the length of a list
name = ["prakash", "suraj", "samarth"]
def print_len(list):
    print(len(list))
    
print_len(name)

#Q2. WAF to print the element of a list ina single line 
def list(list):
    for item in list:
        print(item, end=" ")
print(name)        

#Q3. WAF to find the factorial of a number 5
fact = 1
for i in range(1, 6):
    fact *= i
print(fact)


def factorial(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i
    print(fact)

factorial(8)

#Q4. WAF to converter USD to INR
def converter(usd):
    inr = usd*82.5
    print(usd,"USD=", inr,"INR")
converter(52)    

#Recursion
def show(n):
    if(n == 0):
        return
    print(n)
    show(n-1)
show(5)    

def fact(n):
    if(n == 0 or n == 1):
        return 1
    return fact(n-1)*n

print(fact(9))

#Q4. write a recursive functio to calculate the sum of first n natural numbers
def sum(n):
    if(n== 0):
        return 0
    return sum(n-1)+n
print(sum(9))

#Q5. write a recursive fuction to print all elements in a list 
def print_list(list, idx= 0):
    if(idx== len(list)):
        return
    print(list[idx])
    print_list(list, idx+1)
city = ("patana","gaya","delhi") 
print_list(city)   


##python lec 7
#file l\o:
f = open("hello.py", "r")
data = f.read(100)
print(data)
print(type(data))
f.close()

#CHARACTER         MEANING
#'r'            open for reading(default)
#'w'            open for writing,truncating the file first
#'x'            creat a new file and open it for writing
#'a'            open for writing,appending to the end of the file if it exists
#'b'            binary mode
#'t'            text mode(default)
#'+'            open a disk file for updating(reading and writing)
f = open("hellow.py","a")
f.write("\ni learned python")
f.close()

#Q1. creat a new file "practice.txt"using python. 
with open("hellow.py","w") as f:
    f.write("hi everyone\nwe are learning python file i\o")

#Q2. WAF that replace all occurrences of"java"with"python"in above file
with open("hellow.py","r") as f:
    data = f.read(5)
    
    new_data = data.replace("python", "java")
    print(new_data)
    
    with open("hellow.py","w") as f:
        f.write("new_data")
        
#Q3.search if thew word "learned"exist in the file or not
word = "new"
with open("hellow.py","r") as f:
    data = f.read()
    if(data.find(word) != -1):
        print("found")
    else:
        print("not found")    

 #Q4. WAF to find in which line of file does word"" occur first 
 #print-1 if no found
 
 #Q5. from a file containing number separated by comma, print the count of even number
 
 
 
 ##python lec 8
 #oops(object oriented programming)
class student:
     name = "prakash"

s1 = student()   
print(s1.name)  
 
class car:
    color = "black"
    brand = "BMW"
    
car1 = car()
print(car1.color) 
print(car1.brand)   
 
#__init__ function
class student:
    name = "prakash"
    def __init__(self):
        print(self)
        print("adding new student in database..")
s1 = student()
print(s1)

class student:
    
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("adding new student in database..")
        
s1 = student("prakash", 95)
print(s1.name, s1.marks)

s2 = student("arjun", 54) 
print(s2.name, s2.marks)       

#class & instance attributes
#methods 
class student:
    college_name = "abc"
    
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        
    def welcome(self):
        print("welcome student,", self.name)
    
s1 = student("pk", 94)
s1.welcome()    

#Q1. create student class that takes name & marks of 3 subjects as arguments in constructer. then create a methode to print the avereage.
class student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
            print("hi", self.name, "your avg score is:", sum/3)
            
s1 = student("prakash", [65,95,87])
s1.get_avg()

#static methods
class student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        
    @staticmethod
    def hello():
        print("hello")
        
    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
            print("hi", self.name, "your avg score is:", sum/3)

s1 = student("prakash", [65,95,87])
s1.get_avg()
s1.hello()

#abstraction
class car:
    def __init__(self):
        self.acc = False
        self.brake = False
        self.clutch = False
        
    def start(self):
        self.clutch = True
        self.acc = True
        print("car started..")

car1 =  car()
car1.start()

#ENCAPSULATION
#Q2. create account class with 2 attributes -balance & account no.
#    create methods for debit, credit & printing the balance
class account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account = acc
    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, "was debited")
        print("total balance =", self.get_balance())
        
    def credit(self, amount):
        self.balance += amount
        print("Rs.", amount, "was credited")
        print("total balance =", self.get_balance())
    def get_balance(self):
        return self.balance
        
acc1 = account(22555746,555)
acc1.debit(265)
acc1.credit(100)


##python lec 9

#del keyword
class student:
    def __init__(self, name):
        self.name = name
        
s1 = student("prakash")
print(s1.name)
del s1.name

#private(use underscore[__])
class account:
    def __init__(self, acc_no, acc_pass):
        self.acc_no = acc_no
        self.__acc_pass = acc_pass
        
    def reset_pass(self):
        print(self.__acc_pass)
        
acc1 = account("68498", "asfh")

print(acc1.acc_no)
print(acc1.reset_pass())

class person:
    __name = "pk"
    
    def __hello(self):
        print("hello")
    
    def welcome(self):
        self.__hello()
        
        
p1 = person()
print(p1.welcome())  

#inheritance
class car:
    @staticmethod
    def start():
        print("car started..")
        
    @staticmethod
    def stop():
        print("car stopped.")
    
class toyotacar(car):
    def __init__(self, name):
        self.name = name
        
car1 = toyotacar("fotuner")
car2 = toyotacar("bmw")

print(car1.name)   
print(car1.stop())

#muti inheritance
class car:
    @staticmethod
    def start():
        print("car started..")
        
    @staticmethod
    def stop():
        print("car stopped.")
    
class toyotacar(car):
    def __init__(self, brand):
        self.brand = brand
        
class fortuner(toyotacar):
    def __init__(self, type):
        self.type = type
        
car1 = fortuner("diesel")
car1.start()        

#derived inheritance
class A:
    varA = "welcome to class A"
class B:
    varB = "welcome to class B"
class C(A, B):
    varC = "welcome to class C"
c1 = C()

print(c1.varA)
print(c1.varC)
print(c1.varB)

#SUPERMETHOD
class car:
    def __init__(self, type):
        self.type = type
    @staticmethod
    def start():
        print("car started..")
        
    @staticmethod
    def stop():
        print("car stopped.")
    
class toyotacar(car):
    def __init__(self, name, type):
        self.name = name
        super().__init__(type)

car1 = toyotacar("bmw", "electric")
print(car1.type)

#class method
class person:
    name = "pk"
    
    def changename(self, name):
        self.name = name
        pass
        person.name = name 
        pass
        self.__class__.name = "rahul"
    pass
    @classmethod
    def changename(cls, name):
        cls.name = name    
p1 = person()
p1.changename("rahul")
print(p1.name)
print(person.name)

#property
import builtins
class student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math
        self.percentage = builtins.str((self.phy + self.chem + self.math) / 3) + "%"
 
    def calcpercentage(self):
        self.percentage = builtins.str((self.phy + self.chem + self.math) / 3) + "%"

stu1 = student(98,85,89)
print(stu1.percentage)

stu1.phy = 74
print(stu1.phy)
stu1.calcpercentage()
print(stu1.percentage)


#using propert
import builtins
class student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math
        
    @property
    def percentage(self):
        return builtins.str((self.phy+self.chem+self.math)/3) +"%"
stu1 = student(98,85,89)
print(stu1.percentage)

stu1.phy = 74
print(stu1.percentage)

#polymorphism : operator overloading
a = "prakash" + "kumar"
print(a)

class complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img
        
    def showNumber(self):
        print(self.real,"i+", self.img,"j+")

    def __add__(self, num2): #dunder fuction
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return complex(newReal, newImg)
num1 = complex(1, 3)
num1.showNumber()

num2 = complex(4, 6)
num2.showNumber()

num3 = num1+num2
num3.showNumber()
print(num3)
    
#Q1. define a circle class to creat a circle with redius r using the constructor.
#define an area() method of the class which calculate the area of circle
  #   define a perimeter() method of the class which allow you to calculate the perimeter of the circle
     
class circle:
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return (22/7)*self.radius**2
    def perimeter(self):
        return 2*(22/7)*self.radius
c1 = circle(21)
print(c1.area())
print(c1.perimeter())

#Q2

class employee:
    def __init__(self, role, dept, salary):
        self.role = role
        self.dept = dept
        self.salary = salary
        
    def showdetails(self):
        print("role=", self.role)
        print("dept=", self.dept)
        print("salary=", self.salary)
        
class engineer(employee):
    def __init__(self, name, age):
        self.name = name
        self.age = age
        super().__init__("engineer", "it", "80,000")

eng1 = engineer("prakash", 21)
eng1.showdetails()        
    
    
#Q4
class order:
    def __init__(self, item, price):
        self.item = item
        self.price = price
    
    def __gt__(self, odr2):
        return self.price > odr2.price
    
odr1 = order("chips", 20)
odr2 = order("tea", 15)

print(odr1 > odr2)
        