class Func:
    def prime_num(self, num:int)->bool:
        """
        Q26. Write a function to check if a number is prime

        Time Complexity: O(√n) -> The loop runs from 2 up to the square root of num.
                                This is much faster than a simple loop. For example, if num is 1,000,000, an O(n) loop takes 1,000,000 steps, 
                                while this O(√n) loop only takes 1,000 steps.
        Space Complexity: O(1) -> Constant Space: The amount of memory used does not increase as the input number gets larger. 
        """
        if num <= 1:
            return False
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                return False
        return True
    
    """
    Even Better Approach for making our code run 3 times faster:

    def is_prime_optimized(num: int) -> bool:
        if num <= 1: return False  # Numbers less that or equal to one are excluded
        if num <= 3: return True   # Number 2 and 3 are considered as 2 and 3 are prime
        if num % 2 == 0 or num % 3 == 0:
            return False           # Quickly rule out multiples of 2 & 3
    
    
        i = 5                     # we exclude 4 also as it is an even number
        while i * i <= num:
            if num % i == 0 or num % (i + 2) == 0: # Only check numbers in the form 6k - 1 and 6k + 1
                return False
            i += 6               # Jump by 6 to skip even numbers and multiples of 3
        return True
    """
    def factors_of_num(self, num: int) -> list[int] | None:
        """
        Q. Write a function to calculate factors of a number.

        Time Complexity: O(√n) -> The loop only runs up to the square root of N, 
                                  making it significantly faster for large numbers than checking every digit.

        Space Complexity: O(number of factors) -> The memory used grows based on how many factors the number actually has, 
                                                  as each pair must be stored in the result list.
        """
        if num <= 0:
            return None
        factors = set() # We Use a set to avoid duplicates (like 4x4 for 16)
        for i in range(1, int(num**0.5) + 1):
            if num % i == 0:
                factors.add(i)         # Adds the small factor
                factors.add(num // i)  # Adds the matching large factor    
        return sorted(list(factors))
    def factorial_of_num(self, num: int)-> int | None:
        """
        Q27. Write a function to calculate factorial of a number

        Time Complexity: O(n) -> The loop runs exactly n times (from 1 to num). Each iteration performs a single multiplication, 
                                 so the time grows linearly with the input value.
        Space Complexity: O(1) -> This stays the same regardless of how large num is (excluding the space needed to store the resulting large integer in memory).
        """
        if num is None or num < 0:
            return None
        if num == 0:
            return 1
        factorial = 1
        for i in range(1, num+1):
            factorial *= i
        return factorial
    def sum_avg_max(self, nums: list[int])-> tuple[int, float, int] | None:
        """
        Q28. Write a function that returns:- (sum, average, maximum) from a list
             Input:[10, 20, 30, 40]
             Output:(100, 25.0, 40)

        Time Complexity: O(n)-> The time complexity is O(n) because the loop runs once for each element
        Space Complexity: O(1)-> The space complexity is O(1) as it uses a fixed amount of extra memory regardless of the input size
        """
        if not nums:
            return None
        total = 0
        maximum = nums[0]
        for n in nums:
            total += n
            if n > maximum:
             maximum = n
        return (total, total/len(nums), maximum)
    def case_count(self, word: str)-> str|None:
        """
        Q29. Write a function to count uppercase and lowercase letters in a string
            Input: "PyThOn"
            Output: Uppercase: 3 Lowercase: 3

        Time Comlexit: O(n)-> one pass through the string
        Space Complexity: O(1)-> only two integer counters used
        """
        if word is None or word.isdigit():
            return None
        uppercase = 0
        lowercase = 0
        for s in word:
            if s.isupper():
                uppercase += 1
            elif s.islower():
                lowercase += 1
        return f"Uppercase: {uppercase}, Lowercase: {lowercase}"
    def sum_of_arbitrary_nums(self, *args: int)-> int | None:
        """
        Q30. Write a function that accepts any number of arguments and returns their sum
             (Hint: *args)
        Time Complexit: O(n)-> The time complexity is O(n) because sum() must visit each argument once
        Space Complexity: O(n)-> The space complexity is O(n) because *args stores all arguments in a tuple.
        """  
        if not args:
            return None
        return sum(args)
      

        
