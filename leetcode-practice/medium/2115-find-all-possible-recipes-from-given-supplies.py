# LeetCode 2115. Find All Possible Recipes from Given Supplies — Medium
# https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/
# Submission 2211410409 — Accepted, Python3
#
# My thinking: I keep making any recipe whose ingredients
# are all available, repeating until a full pass adds
# nothing new — a fixpoint loop over the recipes.

from typing import List


class Solution:
    def findAllRecipes(self, recipes: List[str], ingredients: List[List[str]], supplies: List[str]) -> List[str]:
        available = set(supplies)
        ingredient_map = {recipe: set(ings) for recipe, ings in zip(recipes, ingredients)}
        result = []
        changed = True
        while changed:
            changed = False
            for recipe in recipes:
                if recipe not in available and ingredient_map[recipe] <= available:
                    available.add(recipe)
                    result.append(recipe)
                    changed = True
        return result
