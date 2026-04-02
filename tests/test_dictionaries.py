import unittest

from basics.dictionaries import DictionaryBasics

class TestDictionaryBasics(unittest.TestCase):
    def setUp(self):
        self.db = DictionaryBasics()

    # Tests for Q23: lst_to_dict
    def test_lst_to_dict_success(self):
        keys = ["name", "age", "city"]
        values = ["John", 22, "Boston"]
        expected = {'name': 'John', 'age': 22, 'city': 'Boston'}
        self.assertEqual(self.db.lst_to_dict(keys, values), expected)

    def test_lst_to_dict_mismatch_length(self):
        self.assertIsNone(self.db.lst_to_dict(["a", "b"], [1]))

    def test_lst_to_dict_empty(self):
        self.assertIsNone(self.db.lst_to_dict([], []))

    # Tests for Q24: highest_val_key
    def test_highest_val_key_success(self):
        data = {"a": 10, "b": 25, "c": 15}
        self.assertEqual(self.db.highest_val_key(data), "b")

    def test_highest_val_key_empty(self):
        self.assertIsNone(self.db.highest_val_key({}))

    def test_highest_val_negative_values(self):
        data = {"low": -50, "high": -10}
        self.assertEqual(self.db.highest_val_key(data), "high")

    # Tests for Q25: merge_dicts
    def test_merge_dicts_success(self):
        d1 = {"a": 1, "b": 2}
        d2 = {"c": 3, "d": 4}
        expected = {"a": 1, "b": 2, "c": 3, "d": 4}
        self.assertEqual(self.db.merge_dicts(d1, d2), expected)

    def test_merge_dicts_in_place_check(self):
        d1 = {"a": 1}
        d2 = {"b": 2}
        self.db.merge_dicts(d1, d2)
        # Verifying that d1 itself was actually modified (O(1) space behavior)
        self.assertEqual(d1, {"a": 1, "b": 2})

    def test_merge_dicts_both_empty(self):
        self.assertIsNone(self.db.merge_dicts({}, {}))

if __name__ == "__main__":
    unittest.main()
