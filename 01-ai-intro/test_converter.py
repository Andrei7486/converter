import unittest

import pandas as pd

from converter import enumerator, columns_mapper, convert_x


class TestEnumerator(unittest.TestCase):

    def test_basic(self):
        # Each value gets its positional index
        result = enumerator(['a', 'b', 'c'])
        self.assertEqual(result, {'a': 0, 'b': 1, 'c': 2})

    def test_with_duplicates(self):
        # On duplicates the comprehension overwrites the key,
        # keeping the LAST index. 'an' is at positions 0 and 2 -> 2.
        result = enumerator(['a', 'b', 'a'])
        self.assertEqual(result, {'a': 2, 'b': 1})

    def test_empty(self):
        # Empty input -> empty dict
        self.assertEqual(enumerator([]), {})


class TestColumnsMapper(unittest.TestCase):

    def setUp(self):
        # setUp runs before every test method in this class
        self.df = pd.DataFrame({
            "Company": ['Toyota', 'Toyota', 'Hundai', 'Hundai', 'Hundai'],
            "Model":   ['Camry', 'Corolla', 'i10', 'Elantra', 'Kona']
        })

    def test_example_from_task(self):
        # Unique values are numbered in order of first appearance
        result = columns_mapper(['Company', 'Model'], self.df)
        expected = {
            'Company': {'Toyota': 0, 'Hundai': 1},
            'Model':   {'Camry': 0, 'Corolla': 1, 'i10': 2, 'Elantra': 3, 'Kona': 4}
        }
        self.assertEqual(result, expected)

    def test_only_requested_columns(self):
        # Only the requested column ends up in the result
        result = columns_mapper(['Company'], self.df)
        self.assertEqual(list(result.keys()), ['Company'])


class TestConvertX(unittest.TestCase):

    def setUp(self):
        self.df = pd.DataFrame({
            "Company": ['Toyota', 'Toyota', 'Hundai', 'Hundai', 'Hundai'],
            "Model":   ['Camry', 'Corolla', 'i10', 'Elantra', 'Kona']
        })
        self.mapper = {
            'Company': {'Toyota': 0, 'Hundai': 1},
            'Model':   {'Camry': 0, 'Corolla': 1, 'i10': 2, 'Elantra': 3, 'Kona': 4}
        }

    def test_conversion_result(self):
        # Main check from the task, via to_dict(orient="list")
        converted = convert_x(self.df, self.mapper)
        self.assertEqual(
            converted.to_dict(orient="list"),
            {"Company": [0, 0, 1, 1, 1], "Model": [0, 1, 2, 3, 4]}
        )

    def test_original_not_mutated(self):
        # convert_x copies the df, so the original stays unchanged
        before = self.df.to_dict(orient="list")
        convert_x(self.df, self.mapper)
        after = self.df.to_dict(orient="list")
        self.assertEqual(before, after)

    def test_column_not_in_mapper_untouched(self):
        # A column missing from the mapper is left as-is
        mapper = {'Company': {'Toyota': 0, 'Hundai': 1}}
        converted = convert_x(self.df, mapper)
        self.assertEqual(
            converted['Model'].tolist(),
            ['Camry', 'Corolla', 'i10', 'Elantra', 'Kona']
        )


if __name__ == '__main__':
    unittest.main()