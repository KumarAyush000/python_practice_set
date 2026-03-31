class ListBasics:
    """
    A collection of beginner Python list-based practice problems.
    """

    def largest_element(self, numbers: list[int]) -> int | None:
        """
        Q17. Find the largest element in a list.

        Example:
            Input: [4, 9, 1, 20, 7]
            Output: 20

        Time Complexity: O(n)
        Space Complexity: O(1)
        """
        if not numbers:
            return None
        return max(numbers)

    def second_largest(self, numbers: list[int]) -> int | None:
        """
        Q18. Find the second largest element in a list.

        Example:
            Input: [10, 50, 30, 20]
            Output: 30

        Time Complexity: O(n)
        Space Complexity: O(1)
        """
        if not numbers or len(set(numbers)) < 2:
            return None

        largest = second_largest = float("-inf")

        for num in numbers:
            if num > largest:
                second_largest = largest
                largest = num
            elif num > second_largest and num != largest:
                second_largest = num

        return int(second_largest)

    def remove_duplicates(self, nums: list[int]) -> list[int] | None:
        """
        Q19. Remove duplicates from a list while preserving order.

        Example:
            Input: [1, 2, 2, 3, 4, 4, 5]
            Output: [1, 2, 3, 4, 5]

        Time Complexity: O(n^2)
        Space Complexity: O(n)
        """
        if nums is None:
            return None

        unique_numbers = []
        for num in nums:
            if num not in unique_numbers:
                unique_numbers.append(num)
        return unique_numbers

    def element_counter(self, nums: list[int], element: int) -> int | None:
        """
        Q20. Count how many times an element appears in a list.

        Example:
            Input: [1, 2, 3, 2, 2, 4], element = 2
            Output: 3

        Time Complexity: O(n)
        Space Complexity: O(1)
        """
        if nums is None:
            return None
        return nums.count(element)

    def common_elements(self, list1: list[int], list2: list[int]) -> list[int] | None:
        """
        Q21. Find common elements between two lists.

        Example:
            Input: [1, 2, 3, 4]
                   [3, 4, 5, 6]
            Output: [3, 4]

        Approach:
            Uses a set for O(1) average lookup while preserving
            the order of elements from the first list.

        Time Complexity: O(n + m)
        Space Complexity: O(n + m)
        """
        if list1 is None or list2 is None:
            return None

        seen = set()
        common = []
        set2 = set(list2)

        for num in list1:
            if num in set2 and num not in seen:
                common.append(num)
                seen.add(num)

        return common
    """
    # appraoch 1 : If performance is important : T: O(n + m) S: O(n + m)
    def common_elements(self, list1: list[int], list2: list[int]) -> list[int] | None:
        if not list1 or not list2:
            return None
        # set() removes duplicates, & finds the overlap
        common = list(set(list1) & set(list2))
        return common if common else None
    
    # approach 2 : if order preservation matters most : T: O(n * m) S: O(n * m)
    def common_elements(self, list1: list[int], list2: list[int]) -> list[int] | None:
        if list1 is None or list2 is None:
            return None
        common = []
        for num in list1:
            if num in list2 and num not in common:
                common.append(num)
        return common
    """

    def zero_to_end(self, nums: list[int]) -> list[int] | None:
        """
        Q22. Move all zeros to the end.

        Example:
            Input: [1, 0, 2, 0, 3, 0, 4]
            Output: [1, 2, 3, 4, 0, 0, 0]

        Time Complexity: O(n)
        Space Complexity: O(n)
        """
        if nums is None:
            return None
        return [num for num in nums if num != 0] + [0] * nums.count(0)