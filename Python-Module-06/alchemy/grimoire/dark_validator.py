from .dark_spellbook import dark_spell_allowed_ingredients
def validate_ingredients(ingredients: str) -> str:
	ingredients_lower = ingredients.lower()
	allowed_ingredients = dark_spell_allowed_ingredients()
	for ingredient in allowed_ingredients:
		if ingredient in allowed_ingredients:
			return f"{ingredients} - VALID"
	return f"{ingredients} - INVALID"