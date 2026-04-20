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
            
    
