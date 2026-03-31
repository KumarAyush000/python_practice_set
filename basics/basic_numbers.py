class Basics:
    """
    A collection of beginner Python number-based practice problems.
    """

    def num_swap(self, num1: int, num2: int) -> tuple[int, int] | None:
        """
        Q1. Swap two numbers without using a third variable.

        Example:
            Input: 10, 20
            Output: (20, 10)

        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if num1 is None or num2 is None:
            return None
        return num2, num1

    def even_odd(self, nums: int) -> str | None:
        """
        Q2. Check if a number is even or odd.

        Example:
            Input: 7
            Output: "odd"

        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if nums is None:
            return None
        return "even" if nums % 2 == 0 else "odd"

    def largest_num(self, nums: list[int]) -> int | None:
        """
        Q3. Find the largest number in a list.

        Example:
            Input: [10, 25, 17]
            Output: 25

        Time Complexity: O(n)
        Space Complexity: O(1)
        """
        if nums is None or len(nums) == 0:
            return None

        largest = nums[0]
        for num in nums:
            if num > largest:
                largest = num
        return largest

    def number_checker(self, num: int) -> str | None:
        """
        Q4. Check whether a number is positive, negative, or zero.

        Example:
            Input: -5
            Output: "Negative"

        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if num is None:
            return None
        if num > 0:
            return "Positive"
        elif num < 0:
            return "Negative"
        return "Zero"

    def nums_print(self, num_range: int) -> list[int] | None:
        """
        Q5. Print numbers from 1 to a given range.

        Example:
            Input: 5
            Output: [1, 2, 3, 4, 5]

        Time Complexity: O(n)
        Space Complexity: O(n)
        """
        if num_range is None:
            return None
        return [i for i in range(1, num_range + 1)]

    def mul_table(self, num: int) -> list[str] | None:
        """
        Q6. Print the multiplication table of a number.

        Example:
            Input: 5
            Output:
                [
                    "5 X 1 = 5",
                    "5 X 2 = 10",
                    ...
                    "5 X 10 = 50"
                ]

        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if num is None:
            return None
        return [f"{num} X {i} = {num * i}" for i in range(1, 11)]

    def sum_of_numbers(self, till: int) -> int | None:
        """
        Q7. Find the sum of first n natural numbers.

        Example:
            Input: 10
            Output: 55

        Time Complexity: O(n)
        Space Complexity: O(1)
        """
        if till is None:
            return None

        total = 0
        for i in range(1, till + 1):
            total += i
        return total

    def num_of_digits(self, num: int) -> int | None:
        """
        Q8. Count how many digits are in a number.

        Example:
            Input: 98765
            Output: 5

        Time Complexity: O(d)
        Space Complexity: O(d)

        where d = number of digits
        """
        if num is None:
            return None
        return len(str(abs(num)))

    def number_reverse(self, num: int) -> int | None:
        """
        Q9. Reverse a number.

        Example:
            Input: 1234
            Output: 4321

        Time Complexity: O(d)
        Space Complexity: O(d)

        where d = number of digits
        """
        if num is None:
            return None
        return int(str(num)[::-1])

    def palindrome_checker(self, to_check: str | int) -> bool | None:
        """
        Q10. Check whether a number/string is a palindrome.

        Example:
            Input: 121
            Output: True

            Input: "madam"
            Output: True

        Time Complexity: O(n)
        Space Complexity: O(n)

        where n = length of input
        """
        if to_check is None:
            return None

        to_check = str(to_check)
        return to_check == to_check[::-1]