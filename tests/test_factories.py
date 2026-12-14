"""Тесты фабрик операций."""

import unittest

from cookingcli.factories import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline,
)

class TestFactories(unittest.TestCase):

    def test_create_slicer(self):
        slicer = create_slicer(2)
        result = slicer(["картошка"])
        self.assertEqual(result, ["картошка_sliced_2mm"])

    def test_create_marinator(self):
        marinator = create_marinator("соевый соус")
        result = marinator(["курица"])
        self.assertEqual(result, ["курица_in_соевый соус"])

    def test_create_heater(self):
        heater = create_heater(180)
        result = heater(["картошка"])
        self.assertEqual(result, ["картошка_heated_180C"])

    def test_create_pipeline(self):
        slicer = create_slicer(2)
        heater = create_heater(180)
        pipeline = create_pipeline([slicer, heater])

        result = pipeline(["картошка"])

        self.assertEqual(
            result,
            ["картошка_sliced_2mm_heated_180C"]
        )

if __name__ == "__main__":
    unittest.main()