import typing
import abc

class DataProcessor(abc.ABC):
	def __init__(self) -> None:
		self._data: list[tuple[int, str]] = []
		self._rank = 0

	@abc.abstractmethod
	def validate(self, data: typing.Any) -> bool:
		pass

	@abc.abstractmethod
	def ingest(self, data: typing.Any) -> None:
		pass

	def output(self) -> tuple[int, str]:
		return self._data.pop(0)

class NumericProcessor(DataProcessor):
	def validate(self, data: typing.Any) -> bool:
		if type(data) in (int, float):
			return True
		if isinstance(data, list):
			return all(type(item) in (int, float) for item in data)
		return False

	def ingest(self, data: int | float | list[int | float]) -> None:
		if not self.validate(data):
			raise ValueError("Improper numeric data")
		values = data if isinstance(data, list) else [data]
		for value in values:
			self._data.append((self._rank, str(value)))
			self._rank += 1


class TextProcessor(DataProcessor):
	def validate(self, data: typing.Any) -> bool:
		if isinstance(data, str):
			return True
		if isinstance(data, list):
			return all(isinstance(item, str) for item in data)
		return False

	def ingest(self, data: str | list[str]) -> None:
		if not self.validate(data):
			raise ValueError("Improper text data")
		values = data if isinstance(data, list) else [data]
		for value in values:
			self._data.append((self._rank, str(value)))
			self._rank += 1

class LogProcessor(DataProcessor):
	def validate(self, data: typing.Any) -> bool:
		if isinstance(data, dict):
			return all(isinstance(key, str) and isinstance(value, str) for key, value in data.items())
		if isinstance(data, list):
			return all(self.validate(item) for item in data)
		return False
	
	def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
		if not self.validate(data):
			raise ValueError("Improper log data")
		values = data if isinstance(data, list) else [data]
		for value in values:
			text = f"{value['log_level']}: {value['log_message']}"
			self._data.append((self._rank, text))
			self._rank += 1


def main():
	numeric = NumericProcessor()
	text = TextProcessor()
	log = LogProcessor()
	print("=== Code Nexus - Data Processor ===\n")
	print("Testing Numeric Processor...")
	print(f"Trying to validate input '42': {numeric.validate(42)}")
	print(f"Trying to validate input 'Hello': {numeric.validate('Hello')}")
	print("Test invalid ingestion of string 'foo' without prior validation:")
	try:
		numeric.ingest("foo")
	except ValueError as error:
		print(f"Got exception: {error}")
	numeric.ingest([1, 2, 3, 4, 5])
	print("Processing data: [1, 2, 3, 4, 5]")
	print("Extracting 3 values...")
	for index in range(3):
		rank, value = numeric.output()
		print(f"Numeric value {index}: {value}")
	print("\nTesting Text Processor...")
	print(f"Trying to validate input '42': {text.validate(42)}")
	text.ingest(['Hello', 'Nexus', 'World'])
	print("Processing data: ['Hello', 'Nexus', 'World']")
	print(f"Extracting 1 value...")
	rank, value = text.output()
	print(f"Text value 0: {value}")
	print("\nTesting Log Processor...")
	print(f"Trying to validate input 'Hello': {log.validate('Hello')}")
	log.ingest([
		{
			'log_level': 'NOTICE',
			'log_message': 'Connection to server',
		},
		{
			'log_level': 'ERROR',
			'log_message': 'Unauthorized access!!',
		}
	])
	print("Processing data: [{'log_level': 'NOTICE', 'log_message': 'Connection to server'}, {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]")
	print(f"Extracting 2 values...")
	for index in range(2):
		rank, value = log.output()
		print(f"Log entry {index}: {value}")


if __name__ == "__main__":
	main()