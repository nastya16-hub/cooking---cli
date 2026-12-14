"""Тесты конвейера обработки ингредиентов."""

import unittest

from cookingcli.pipeline import CookingPipeline
from cookingcli.factories import create_slicer, create_heater

class TestCookingPipeline(unittest.TestCase):

    def test_pipeline_process(self):
        slicer = create_slicer(2)
        heater = create_heater(180)

        pipeline = CookingPipeline([slicer, heater])

        result = pipeline.process(["картошка"])

        self.assertEqual(
            result,
            ["картошка_sliced_2mm_heated_180C"]
        )

    def test_pipeline_length(self):
        pipeline = CookingPipeline([
            create_slicer(2),
            create_heater(180),
        ])

        self.assertEqual(len(pipeline), 2)

    def test_pipeline_iteration(self):
        slicer = create_slicer(2)
        heater = create_heater(180)

        pipeline = CookingPipeline([slicer, heater])

        operations = list(pipeline)

        self.assertEqual(len(operations), 2)
        self.assertIs(operations[0], slicer)
        self.assertIs(operations[1], heater)

if __name__ == "__main__":
    unittest.main()