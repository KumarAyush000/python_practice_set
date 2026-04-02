class DictionaryBasics:
    def lst_to_dict(self, keys: list, values: list)-> dict|None:
        """
        Q23. Create a dictionary from two lists
        Input: keys = ["name", "age", "city"] values = ["John", 22, "Boston"]
        Output: {'name': 'John', 'age': 22, 'city': 'Boston'}

        Time Complexity: O(n) -> The time complexity is linear, where n is the number of elements in the shorter of the two lists. 
        Space Complexity: O(n) -> The resulting dictionary must store all key-value pairs, which requires O(n) space in memory.
        """
        if not keys or not values or len(keys) != len(values):
            return None    
        return dict(zip(keys, values))
    
    def highest_val_key(self, dictionary: dict) -> str|None:
        """
        Q24. Find the key with the highest value
        Input: {"a": 10, "b": 25, "c": 15}
        Output: "b"

        Time Complexity: O(n) -> The loop visits each of the key-value pairs exactly once to perform the if comparison.
        Space Complexity: O(1) -> only storing two variables (highest_key and highest_value) regardless of how large the dictionary grows
        """
        if not dictionary:
            return None
        highest_key = None
        highest_val = float('-inf')

        for key, value in dictionary.items():
            if value > highest_val:
                highest_val = value
                highest_key = key
        return highest_key
    def merge_dicts(self, dict1: dict, dict2: dict)-> dict| None:
        """
        Q25. Merge two dictionaries
        Input: d1 = {"a": 1, "b": 2}
               d2 = {"c": 3, "d": 4}
        Output: {"a": 1, "b": 2, "c": 3, "d": 4}

        Time Complexity: O(m + n) -> m is the number of items in dict1 and n is the number of items in dict2
        Space Complexity: O(1) -> Because we are modifying dict1 directly rather than creating a brand-new dictionary
        """
        if not dict1 and not dict2:
            return None
        dict1.update(dict2)
        return dict1
        #for creating a new dictionary rather than modifying inplace
        # return dict1 | dict2 
        # T: O(m+n) S:(m +n) -> as we are creating a new dict
        