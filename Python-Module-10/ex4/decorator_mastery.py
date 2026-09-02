from typing import Callable
from functools import wraps
from time import perf_counter, sleep

def spell_timer(func: Callable) -> Callable:
	@wraps(func)
	def wrapper(*args, **kwargs):
		print(f"Casting {func.__name__}...")
		start = perf_counter()
		result = func(*args, **kwargs)
		elapsed = perf_counter() - start
		print(f"Spell completed in {elapsed:.3f} seconds")
		return result
	return wrapper

def power_validator(min_power: int) -> Callable:
	def decorator(func: Callable) -> Callable:
		@wraps(func)
		def wrapper(*args, **kwargs):
			if "power" in kwargs:
				power = kwargs["power"]
			elif len(args) >= 3:
				power = args[2]
			elif len(args) >= 2:
				power = args[1]
			else:
				raise TypeError("Power argument is required")
			if power < min_power:
				return "Insufficient power for this spell"
			return func(*args, **kwargs)
		return wrapper
	return decorator

def retry_spell(max_attempts: int) -> Callable:
	def decorator(func: Callable) -> Callable:
		@wraps(func)
		def wrapper(*args, **kwargs):
			for attempt in range(1, max_attempts + 1):
				try:
					return func(*args, **kwargs)
				except Exception:
					if attempt < max_attempts:
						print(
							f"Spell failed, retrying... "
							f"(attempt {attempt}/{max_attempts})"
						)
			return f"Spell casting failed after {max_attempts} attempts"
		return wrapper
	return decorator
		
class MageGuild:
	@staticmethod
	def validate_mage_name(name: str) -> bool:
		return (
			len(name) >= 3
			and all(
				character.isalpha() or character == " "
				for character in name
			)
		)
	@power_validator(10)
	def cast_spell(self, spell_name: str, power: int) -> str:
		return f"Successfully cast {spell_name} with {power} power"

@spell_timer
def fireball() -> str:
	sleep(0.1)
	return "Fireball cast!"

def create_unstable_spell() -> Callable:
	attempts = 0

	@retry_spell(max_attempts=3)
	def unstable_spell() -> str:
		nonlocal attempts
		attempts += 1
		if attempts < 3:
			raise RuntimeError("Spell failed")
		return "Waaaaaaagh spelled !"
	return unstable_spell


def main() -> None:
	print("Testing spell timer...")
	print(f"Result: {fireball()}")
	print("\nTesting retrying spell...")
	unstable_spell = create_unstable_spell()
	print(unstable_spell())
	print("\nTesting MageGuild...")
	print(MageGuild.validate_mage_name("Gandalf"))
	print(MageGuild.validate_mage_name("G4"))
	guild = MageGuild()
	print(guild.cast_spell("Lightning", 15))
	print(guild.cast_spell("Lightning", 5))

if __name__ == "__main__":
	main()