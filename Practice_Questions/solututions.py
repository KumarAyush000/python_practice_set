"""
Question1:
Write a program which will find all such numbers which are divisible by 7 but are not a multiple of 5,
between 2000 and 3200 (both included).
The numbers obtained should be printed in a comma-separated sequence on a single line.

Hints: 
Consider use range(#begin, #end) method

"""
def divisibles():
    l = []
    for i in range(2000, 3201):
        if (i % 7 == 0) and (i % 5 != 0):
            l.append(str(i))

    print (','.join(l))


divisibles()

"""
Question2:
Write a program which can compute the factorial of a given numbers.
The results should be printed in a comma-separated sequence on a single line.
Suppose the following input is supplied to the program:
8
Then, the output should be:
40320

Hints:
In case of input data being supplied to the question, it should be assumed to be a console input.
"""
def factorial_finder(num:int)->int:
    factorial = 1
    if num == 0:
        print(1)
    for i in range(1, num+1):
        factorial *= i

    print(factorial)

factorial_finder(8)
            
"""
Question3:
With a given integral number n, write a program to generate a dictionary that contains (i, i*i) such that is an integral number between 1 and n (both included). and then the program should print the dictionary.
Suppose the following input is supplied to the program:
8
Then, the output should be:
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64}

Hints:
In case of input data being supplied to the question, it should be assumed to be a console input.
Consider use dict()
"""
def nums_square(nums:int)->dict[int, int]:
    squares = {}
    for n in range (1, nums+1):
        squares[n] = n*n
    
    print(squares)

nums_square(8)

"""
Question4:
Write a program which accepts a sequence of comma-separated numbers from console and generate a list and a tuple which contains every number.
Suppose the following input is supplied to the program:
34,67,55,33,12,98
Then, the output should be:
['34', '67', '55', '33', '12', '98']
('34', '67', '55', '33', '12', '98')

Hints:
In case of input data being supplied to the question, it should be assumed to be a console input.
tuple() method can convert list to tuple
"""
def generate_tuple_and_list():
    nums = list(input("Enter numbers separated by comma (,): ").split(","))
    print(nums)
    print(tuple(nums))

generate_tuple_and_list()

"""
Question5:
Define a class which has at least two methods:
getString: to get a string from console input
printString: to print the string in upper case.
Also please include simple test function to test the class methods.

Hints:
Use __init__ method to construct some parameters
"""
class Test():
    def __init__(self):
        self.s = ""

    def getString(self):
        self.s = input("Enter a word: ")

    def printString(self):
        print(self.s.upper())


obj1 = Test()
obj1.getString()
obj1.printString()

"""
Question6:
Write a program that calculates and prints the value according to the given formula:
Q = Square root of [(2 * C * D)/H]
Following are the fixed values of C and H:
C is 50. H is 30.
D is the variable whose values should be input to your program in a comma-separated sequence.
Example
Let us assume the following comma separated input sequence is given to the program:
100,150,180
The output of the program should be:
18,22,24

Hints:
If the output received is in decimal form, it should be rounded off to its nearest value (for example, if the output received is 26.0, it should be printed as 26)
In case of input data being supplied to the question, it should be assumed to be a console input. 
"""
import math
def square_root_of():
    C = 50
    H = 30
    D = list(input("Enter the value for D: ").split(","))
    Q = []
    for value in D:
        value = int(value)
        Q.append(math.sqrt((2*C*value)/H))
    
    for value in Q:
        print(int(value), end=",")

square_root_of()

"""
Question7:
Write a program which takes 2 digits, X,Y as input and generates a 2-dimensional array. The element value in the i-th row and j-th column of the array should be i*j.
Note: i=0,1.., X-1; j=0,1..,Y-1
Example
Suppose the following inputs are given to the program:
3,5
Then, the output of the program should be:
[[0, 0, 0, 0, 0], [0, 1, 2, 3, 4], [0, 2, 4, 6, 8]] 

Hints:
Note: In case of input data being supplied to the question, it should be assumed to be a console input in a comma-separated form.

"""
def two_dimensionla_array():
    user_input = input("Enter the numbers separated by comma (,): ")
    dimensions = [int(x) for x in user_input.split(",")]
    row_num = dimensions[0]
    column_num = dimensions[1]
    final_array = [[0 for col in range(column_num)] for row in range(row_num)]
    for row in range(row_num):
        for col in range(column_num):
            final_array[row][col] = row*col
    print(final_array)

two_dimensionla_array()

"""
Question 8
Level 2

Question:
Write a program that accepts a comma separated sequence of words as input and prints the words in a comma-separated sequence after sorting them alphabetically.
Suppose the following input is supplied to the program:
without,hello,bag,world
Then, the output should be:
bag,hello,without,world

Hints:
In case of input data being supplied to the question, it should be assumed to be a console input.
"""

def sorting_words()->str:
    words = list(input("Enter the words separated by comma (,): ").split(","))
    words.sort()
    print(",".join(words))
        
    
sorting_words()

"""
Question 9
Level 2

Question:
Write a program that accepts sequence of lines as input and prints the lines after making all characters in the sentence capitalized.
Suppose the following input is supplied to the program:
Hello world
Practice makes perfect
Then, the output should be:
HELLO WORLD
PRACTICE MAKES PERFECT

Hints:
In case of input data being supplied to the question, it should be assumed to be a console input.
"""
def capitalized():
    words = []
    while True:
        user_input = input("Enter the words ('press X to exit'): ").lower()
        if user_input == 'x':
            break
        words.append(user_input)
    for word in words:
        print(word.upper())
        
capitalized()
            
"""
Question 10
Level 2

Question:
Write a program that accepts a sequence of whitespace separated words as input and prints the words after removing all duplicate words and sorting them alphanumerically.
Suppose the following input is supplied to the program:
hello world and practice makes perfect and hello world again
Then, the output should be:
again and hello makes perfect practice world

Hints:
In case of input data being supplied to the question, it should be assumed to be a console input.
We use set container to remove duplicated data automatically and then use sorted() to sort the data.
"""
def sorted_lst():
    user_input = input("Enter the words separated by spaces: ").split()
    words = []
    for i in user_input:
        if i not in words:
            words.append(i.lower())
    words.sort()
    print(" ".join(words))
    
sorted_lst()

"""
Question 11
Level 2

Question:
Write a program which accepts a sequence of comma separated 4 digit binary numbers as its input and then check whether they are divisible by 5 or not. The numbers that are divisible by 5 are to be printed in a comma separated sequence.
Example:
0100,0011,1010,1001
Then the output should be:
1010
Notes: Assume the data is input by console.

Hints:
In case of input data being supplied to the question, it should be assumed to be a console input.
"""
def divisible_by_five():
    numbers = input("Enter the 4 digit binary numbers separated by commas: ").split(",")
    for number in numbers:
        if int(number) % 5 == 0:
            print(number)
    
divisible_by_five()

"""
Question 12
Level 2

Question:
Write a program, which will find all such numbers between 1000 and 3000 (both included) such that each digit of the number is an even number.
The numbers obtained should be printed in a comma-separated sequence on a single line.

Hints:
In case of input data being supplied to the question, it should be assumed to be a console input.
"""
def all_even_digits():
    for number in range(1000, 3001):
        str_number = str(number)
        if all(int(digit) % 2 == 0 for digit in str_number):
            print(number, end=",")
            
all_even_digits()

"""
Question 13
Level 2

Question:
Write a program that accepts a sentence and calculate the number of letters and digits.
Suppose the following input is supplied to the program:
hello world! 123
Then, the output should be:
LETTERS 10
DIGITS 3

Hints:
In case of input data being supplied to the question, it should be assumed to be a console input.
"""
def letter_and_digit_count():
    user_input = list(input("Enter the sentence: ").strip(" !"))
    letter_count = 0
    digit_count = 0
    for i in user_input:
        if i.isdigit():
            digit_count += 1
        elif i.isalpha():
            letter_count += 1
    
    print(f"LETTERS {letter_count}")
    print(f"DIGITS {digit_count}")
    
letter_and_digit_count()

"""
Question 14
Level 2

Question:
Write a program that accepts a sentence and calculate the number of upper case letters and lower case letters.
Suppose the following input is supplied to the program:
Hello world!
Then, the output should be:
UPPER CASE 1
LOWER CASE 9
"""
def upper_lower_count():
    sentence = input("Enter the sentence: ").strip(" !")
    upper_count = 0
    lower_count = 0
    for s in sentence:
        if s.isupper():
            upper_count += 1
        elif s.islower():
            lower_count += 1
            
    print(f"UPPER CASE {upper_count}")
    print(f"LOWER CASE {lower_count}")
    
upper_lower_count()

"""
Question 15
Level 2

Question:
Write a program that computes the value of a+aa+aaa+aaaa with a given digit as the value of a.
Suppose the following input is supplied to the program:
9
Then, the output should be:
11106

Hints:
In case of input data being supplied to the question, it should be assumed to be a console input.
"""
def value_computation(a, terms=4):
    value = 0
    for i in range(1, terms + 1):
        value += int(str(a) * i)
    return value

print(value_computation(9))

"""
Question 16
Level 2

Question:
Use a list comprehension to square each odd number in a list. The list is input by a sequence of comma-separated numbers.
Suppose the following input is supplied to the program:
1,2,3,4,5,6,7,8,9
Then, the output should be:
1,9,25,49,81
"""
def odd_n_square():
    nums = input("Enter numbers: ").split(",")
    result = [str(int(num)**2) for num in nums if int(num) % 2 != 0]
    
    print(",".join(result))

odd_n_square()

"""
Question 17
Level 2

Question:
Write a program that computes the net amount of a bank account based a transaction log from console input. The transaction log format is shown as following:
D 100
W 200

D means deposit while W means withdrawal.
Suppose the following input is supplied to the program:
D 300
D 300
W 200
D 100
Then, the output should be:
500
"""
def bank_account_amount():
    balance = 0
    while True:
        console = input("Enter (W) for Withdrawl (D) for deposit or (X) for exit: ").strip().lower()
        if console == 'd':
            deposit_amount = int(input("Enter the deposit amount: "))
            balance += deposit_amount
            continue
        elif console == 'w':
            withdrawl_amount = int(input("Enter the withdrawl amount: "))
            balance -= withdrawl_amount
            continue
        elif console == 'x':
            print(balance)
            break
        else:
            print("Invalid input. Try Again!")
            continue
        
bank_account_amount()

"""
Question 18
Level 3

Question:
A website requires the users to input username and password to register. Write a program to check the validity of password input by users.
Following are the criteria for checking the password:
1. At least 1 letter between [a-z]
2. At least 1 number between [0-9]
1. At least 1 letter between [A-Z]
3. At least 1 character from [$#@]
4. Minimum length of transaction password: 6
5. Maximum length of transaction password: 12
Your program should accept a sequence of comma separated passwords and will check them according to the above criteria. Passwords that match the criteria are to be printed, each separated by a comma.
Example
If the following passwords are given as input to the program:
ABd1234@1,a F1#,2w3E*,2We3345
Then, the output of the program should be:
ABd1234@1
"""
import re
def password_eligibility_checker():
    passwords = input("Enter passwords to check: ").split(",")
    pattern = "^(?=.*[a-z])(?=.*[0-9])(?=.*[A-Z])(?=.*[$#@])[a-zA-Z0-9$#@]{6,12}$"
    valid_passwords = [passwd for passwd in passwords if re.search(pattern, passwd)]
    for password in valid_passwords:
        return password
    
print(password_eligibility_checker())
    
"""
Question 19
Level 3

Question:
You are required to write a program to sort the (name, age, height) tuples by ascending order where name is string, age and height are numbers. The tuples are input by console. The sort criteria is:
1: Sort based on name;
2: Then sort based on age;
3: Then sort by score.
The priority is that name > age > score.
If the following tuples are given as input to the program:
Tom,19,80
John,20,90
Jony,17,91
Jony,17,93
Json,21,85
Then, the output of the program should be:
[('John', '20', '90'), ('Jony', '17', '91'), ('Jony', '17', '93'), ('Json', '21', '85'), ('Tom', '19', '80')]
"""

# function to sort the tuple   
def sort(tuples):
    return sorted(tuples, key = lambda x: (x[0], x[1], x[2]))
 
 
a = [("Tom",19,80), ("John",20,90), ("Jony",17,91),("Jony",17,93),("Json",21,85)]
print(sort(a))
            
"""
Question 20
Level 3

Question:
Define a class with a generator which can iterate the numbers, which are divisible by 7, between a given range 0 and n.

Hints:
Consider use yield
"""
def divisibles_of_7(n):
    for i in range(1,n+1):
        if i % 7 == 0:
            yield i
            
for i in divisibles_of_7(100):
    print(i)

    
"""
Question 21
Level 3

Question
A robot moves in a plane starting from the original point (0,0). The robot can move toward UP, DOWN, LEFT and RIGHT with a given steps. The trace of robot movement is shown as the following:
UP 5
DOWN 3
LEFT 3
RIGHT 2
¡­
The numbers after the direction are steps. Please write a program to compute the distance from current position after a sequence of movement and original point. If the distance is a float, then just print the nearest integer.
Example:
If the following tuples are given as input to the program:
UP 5
DOWN 3
LEFT 3
RIGHT 2
Then, the output of the program should be:
2
"""
import math
def distance_tracker():
    plane_location = [0, 0]
    while True:
        user_choice = input("Enter from the following (U,D,L,R) or (X) to exit: ").lower()
        match user_choice:
            case "u":
                up_direction = int(input("Enter the number: "))
                plane_location[1] += up_direction
                continue
            case "d":
                down_direction = int(input("Enter the number: "))
                plane_location[1] -= down_direction
                continue
            case "l":
                left_direction = int(input("Enter the number: "))
                plane_location[0] -= left_direction
                continue
            case "r":
                right_direction =int(input("Enter the number: "))
                plane_location[0] += right_direction 
                continue
            case "x":
                break
            case _:
                print("Invalid Input")
                continue
                
    plane_distance = math.sqrt(plane_location[0]**2 + plane_location[1]**2)
    print(int(plane_distance))
    
distance_tracker()
        
"""
Question 22
Level 3

Question:
Write a program to compute the frequency of the words from the input. The output should output after sorting the key alphanumerically. 
Suppose the following input is supplied to the program:
New to Python or choosing between Python 2 and Python 3? Read Python 2 or Python 3.
Then, the output should be:
2:2
3.:1
3?:1
New:1
Python:5
Read:1
and:1
between:1
choosing:1
or:2
to:1
"""
def word_frequency():
    words_dict = {}
    user_input = list(input("Enter the sentence: ").split())
    for i in user_input:
        if i in words_dict:
            words_dict[i] += 1
        else:
            words_dict[i] = 1
    
    for key,value in words_dict.items():
        print(f"{key}: {value}")

word_frequency()    

"""
Question 23
level 1

Question:
    Write a method which can calculate square value of number

Hints:
    Using the ** operator
"""
def num_square(num:int)->int:
    return(num**2)
    
print(num_square(2))

"""
Question:
Define a function which can print a dictionary where the keys are numbers between 1 and 3 (both included) and the values are square of keys.

Hints:

Use dict[key]=value pattern to put entry into a dictionary.
Use ** operator to get power of a number.
"""
def keys_square(num_range:int)->dict[int, int]:
    sqr_dict = {}
    for i in range(1, num_range + 1):
        sqr_dict[i] = i**2
    return sqr_dict
    
print(keys_square(3))

"""
Question:
Write a program which can filter even numbers in a list by using filter function. The list is: [1,2,3,4,5,6,7,8,9,10].

Hints:

Use filter() to filter some elements in a list.
Use lambda to define anonymous functions.
"""
def even_num(lst:list[int])->int:
    even_numbers = filter(lambda x:x%2 == 0, lst)
    for num in even_numbers:
        print(num)
    
even_num([1,2,3,4,5,6,7,8,9,10])

"""
Question:
Write a program which can map() to make a list whose elements are square of elements in [1,2,3,4,5,6,7,8,9,10].

Hints:

Use map() to generate a list.
Use lambda to define anonymous functions.
"""
def sqr_elements(lst:list[int])->int:
    sqr_nums = map(lambda x:x**2 , lst)
    for n in sqr_nums:
        print(n)
        
sqr_elements([1,2,3,4,5,6,7,8,9,10])

"""
Question:
Write a program which can map() and filter() to make a list whose elements are square of even number in [1,2,3,4,5,6,7,8,9,10].

Hints:

Use map() to generate a list.
Use filter() to filter elements of a list.
Use lambda to define anonymous functions.
"""

def square_of_even(lst:list)->int:
    even_sqr = map(lambda x:x**2 ,filter(lambda x:x%2 == 0 ,lst))
    for n in even_sqr:
        print(n)
        

square_of_even([1,2,3,4,5,6,7,8,9,10])

"""
Question:
Define a class named Circle which can be constructed by a radius. The Circle class has a method which can compute the area. 

Hints:

Use def methodName(self) to define a method.
"""
import math
class Circle:
    def __init__(self, radius):
        self.radius = radius
        
    def area(self):
         return(math.pi * (self.radius)**2)
        
c1 = Circle(2)
print(c1.area())

"""
Define a class named Rectangle which can be constructed by a length and width. The Rectangle class has a method which can compute the area. 

Hints:

Use def methodName(self) to define a method.
"""
class Rectangle:
    def __init__(self, length:int, width:int):
        self.length = length
        self.width = width
        
    def area(self):
        return self.length * self.width
        
r1 = Rectangle(2,3)
print(r1.area())

"""
Define a class named Shape and its subclass Square. The Square class has an init function which takes a length as argument. Both classes have a area function which can print the area of the shape where Shape's area is 0 by default.

Hints:

To override a method in super class, we can define a method with the same name in the super class.
"""
class Shape:
    def __init__(self):
        pass
    def area(self):
        pass
    
class Square(Shape):
    def __init__(self, side:int):
        self.side = side
        
    def area(self):
        return (self.side)**2
        
sq1 = Square(4)
print(sq1.area())

"""
Write a function to compute 5/0 and use try/except to catch the exceptions.

Hints:

Use try/except to catch exceptions.
"""
def num_div(num:int):
    try:
        return (5/num)
    except ZeroDivisionError as e:
        return(f"Error: {e}")
        
print(num_div(0))
        

"""
Question:

Please write a program to compress and decompress the string "hello world!hello world!hello world!hello world!".

Hints:
Use zlib.compress() and zlib.decompress() to compress and decompress a string.
"""
import zlib

def compress_decompress():
    # The string must be encoded into bytes first
    s = b"hello world!hello world!hello world!hello world!"
    
    # Compress the bytes
    t = zlib.compress(s)
    print(f"Compressed: {t}")
    
    # Decompress the bytes
    u = zlib.decompress(t)
    
    # Decode back to a string for printing
    print(f"Decompressed: {u.decode()}")

if __name__ == "__main__":
    compress_decompress()

"""
Question:

Please write a program to randomly generate a list with 5 even numbers between 100 and 200 inclusive.
Hints:
Use random.sample() to generate a list of random values.
"""
import random
def random_even_nums():
    random_nums = random.sample([i for i in range(100, 201) if i%5==0],5 )
    return random_nums
    
print(random_even_nums())

"""
Question:

Please write a program to randomly generate a list with 5 numbers, which are divisible by 5 and 7 , between 1 and 1000 inclusive.
"""
import random
def random_nums_div_by_5_and_7():
    nums = random.sample([i for i in range(1,1001) if i%5 == 0 and i%7==0], 5)
    return nums
    
print(random_nums_div_by_5_and_7())

"""
Question:

Please write a program using generator to print the numbers which can be divisible by 5 and 7 between 0 and n in comma separated form while n is input by console.

Example:
If the following n is given as input to the program:

100

Then, the output of the program should be:

0,35,70

Hints:
Use yield to produce the next value in generator.
"""
def numGenerator(n:int)->int:
    for i in range(n+1):
        if i % 5 == 0 and i % 7 == 0:
            yield i
            

values = []
for i in numGenerator(100):
    values.append(str(i))
    
    
print(",".join(values))

"""
Question:

Please write a binary search function which searches an item in a sorted list. The function should return the index of element to be searched in the list.

Hints:
Use if/elif to deal with conditions.
"""
def index_finder(lst:list, target:int)->int:
    low = 0
    high = len(lst)-1
    
    while low <= high:
        mid = (low + high)//2
        
        if lst[mid] == target:
            return mid
        elif lst[mid] > target:
            high = mid -1
        else:
            low = mid + 1
            
    return None
    
print(index_finder([20,30,40,50,60,70,80,90], 80))

"""
Question:

Please write a program to generate all sentences where subject is in ["I", "You"] and verb is in ["Play", "Love"] and the object is in ["Hockey","Football"].

Hints:
Use list[index] notation to get a element from a list.
"""

def combination_gen():
    subject = ["I", "You"]
    verb = ["Play", "Love"]
    objects = ["Hockey","Football"]
    
    for s in subject:
        for v in verb:
            for o in objects:
                print(f"{s} {v} {o}")
                
combination_gen()

"""
Question:

Please write a program to generate all sentences where subject is in ["I", "You"] and verb is in ["Play", "Love"] and the object is in ["Hockey","Football"].

Skip the combination where subject is 'I' and verb is 'play'.
"""

import itertools

subject = ["I", "You"]
verb = ["Play", "Love"]
objects = ["Hockey","Football"]

for s,v,o in itertools.product(subject, verb, objects):
    
    if s == "I" and v == "Play":
        continue
    
    print(f"{s} {v} {o}")

"""
Please write a program to print the list after removing delete even numbers in [5,6,77,45,22,12,24].

Hints:
Use list comprehension to delete a bunch of element from a list.
"""
li = [5,6,77,45,22,12,24]
li = [l for l in li if l % 2 != 0]
print(li)
