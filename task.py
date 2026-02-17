#Q1

name=input("please enter your name: ")
age=input("please enter your age: ")

print(f"hello {name} , you are {age} years old")

print("="*80)
#Q2
num1=int(input("enter the first number: "))
num2=int(input("enter the second number: "))

print(num1+num2,end=" ")
print(num1-num2,end=" ")
print(num1*num2, end=" ")
print(num1/num2)

print("="*80)
#Q3
a=10 ; b=2.5 ; c="akram" ; d=True
print(type(a))
print(type(b))
print(type(c))
print(type(d))

print("="*80)
#Q4
x=input(" enter the value: ")
print(type(x))
a=int(x)
print(type(a))
b=float(x)
print(type(b))
print("="*80)
#Q5
text="python programming"
print(text[0])
print(text[-1])
print(len(text))
print(text.upper())
print(text.replace("python","java"))

print("="*80)
# Q6
str=input(" enter your skills: ")
print(str[0])
print(str[-1])
skill="python"
if skill in str :
    print("found")
else:
    print("not found")

print("="*80)
## Q7
word="programming"
print(word[0:7])
print(word[7:])
print(word[::-1])

print("="*80)
##Q8
mystring=input("enter my string: ")  # python

print(mystring[1:5])
print("="*80)

##Q9
numbers=list(range(1,6))
print(numbers)
print(max(numbers),end=" ")
print(min(numbers))
numbers.append(20)
print(numbers)
print(numbers.pop())
print(numbers)

print("="*80)
##Q10
numbers=[10,20,30,40,50]
numbers[2]=35
print(numbers)
numbers.reverse()
print(numbers)

# part 6 tuples
## Q11
mytuple=tuple(range(1,5))
print(mytuple)
print(mytuple[1])
mytuple[1]= 9
print(mytuple) # tuple are immutable ,you can not add or delete

print("="*80)
# #Q12
mytuple=(12,"akram",True,50)
mytuple=list(mytuple)
mytuple.append("osama")
print(mytuple)
mytuple=tuple(mytuple)
print(mytuple)
print("="*80)
# part set
##Q13
nums={1,2,3,3,4,5}
print(nums) # set are unduplicated 
print("="*80)
##Q14
mysentence=input("please enter a sentence: ")
print(len(mysentence))
print(mysentence.split())
print(mysentence[::-1])
print(mysentence.replace("o","t"))






