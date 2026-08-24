from .light_spellbook import light_spell_allowed_ingredients
def validate_ingredients(ingredients: str) -> str:
	ingredients_lower = ingredients.lower()
	allowed_ingredients = light_spell_allowed_ingredients()
	for ingredient in allowed_ingredients:
		if ingredients in ingredients_lower:
			return f"{ingredients} - VALID"

	return f"{ingredients} - INVALID"