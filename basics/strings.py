class Strings:
    """
    A collection of beginner Python string-based practice problems.
    """

    def reverse_string(self, word: str) -> str | None:
        """
        Q11. Reverse a string.

        Example:
            Input: "python"
            Output: "nohtyp"

        Time Complexity: O(n)
        Space Complexity: O(n)
        """
        if word is None:
            return None
        return word[::-1]

    def palindrome_checker(self, word: str) -> bool | None:
        """
        Q12. Check if a string is a palindrome.

        Example:
            Input: "madam"
            Output: True

        Time Complexity: O(n)
        Space Complexity: O(n)
        """
        if word is None:
            return None
        return word == word[::-1]

    def vowel_count(self, word: str) -> int | None:
        """
        Q13. Count vowels in a string.

        Example:
            Input: "interview"
            Output: 4

        Time Complexity: O(n)
        Space Complexity: O(1)
        """
        if word is None:
            return None

        vowel_count = 0
        for char in word:
            if char.lower() in "aeiou":
                vowel_count += 1
        return vowel_count

    def word_freq(self, word: str) -> dict[str, int] | None:
        """
        Q14. Count frequency of each character in a string.

        Example:
            Input: "banana"
            Output: {'b': 1, 'a': 3, 'n': 2}

        Time Complexity: O(n)
        Space Complexity: O(k)

        where k = number of unique characters
        """
        if word is None:
            return None

        frequency = {}
        for char in word:
            frequency[char] = frequency.get(char, 0) + 1
        return frequency

    def space_remover(self, word: str) -> str | None:
        """
        Q15. Remove all spaces from a string.

        Example:
            Input: "hello world python"
            Output: "helloworldpython"

        Time Complexity: O(n)
        Space Complexity: O(n)
        """
        if word is None:
            return None
        return word.replace(" ", "")

    def first_non_repeating_char(self, word: str) -> str | None:
        """
        Q16. Find the first non-repeating character in a string.

        Example:
        Input: "swiss"
        Output: "w"

        Time Complexity: O(n)
        Space Complexity: O(k)

        where k = number of unique characters
        """
        if word is None:
            return None
        frequency = {}
        for char in word:
            frequency[char] = frequency.get(char, 0) + 1

        for char in word:
            if frequency[char] == 1:
                return char
        return None