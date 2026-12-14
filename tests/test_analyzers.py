"""Тесты анализатора рецептов."""

import unittest

from cookingcli.analyzers import Recipe
from cookingcli.factories import create_slicer, create_heater

class TestRecipe(unittest.TestCase):

    def test_recipe_call(self):
        recipe = Recipe(["картошка", "морковка"])
        slicer = create_slicer(2)

        result = recipe(slicer)

        self.assertEqual(
            result,
            ["картошка_sliced_2mm", "морковка_sliced_2mm"]
        )

    def test_recipe_length(self):
        recipe = Recipe(["картошка", "морковка", "курица"])

        self.assertEqual(len(recipe), 3)

    def test_recipe_history(self):
        recipe = Recipe(["картошка"])
        slicer = create_slicer(2)
        heater = create_heater(180)

        recipe(slicer)
        recipe(heater)

        self.assertEqual(
            recipe.history(),
            ["slice_2mm", "heat_180C"]
        )

    def test_recipe_string(self):
        recipe = Recipe(["картошка", "морковка"])

        self.assertIn("ингредиентов: 2", str(recipe))

if __name__ == "__main__":
    unittest.main()