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

	def ingest(self, data: int | float | list[int, float]) -> None:
		if not self.validate(data):
			raise ValueError()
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
			raise ValueError()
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
			raise ValueError()
		values = data if isinstance(data, list) else [data]
		for value in values:
			text = f"{value['log_level']}: {value['log_message']}"
			self._data.append((self._rank, text))
			self._rank += 1



class DataStream():
	def __init__(self) -> None:
		self._processors: list[DataProcessor] = []
	
	def register_processor(self, proc: DataProcessor) -> None:
		self._processors.append(proc)
	
	def process_stream(self, stream: list[typing.Any]) -> None:
		for element in stream:
			for processor in self._processors:
				if processor.validate(element):
					processor.ingest(element)
					break
			else:
				print(f"DataStream error - Can't process element in stream: {element}")
	
	def print_processors_stats(self) -> None:
		print("== DataStream statistics ==")
		if not self._processors:
			print("No processor found, no data")
			return
		for processor in self._processors:
			name = processor.__class__.__name__
			print(f"{name}: total {processor._rank} items processed, remaining {len(processor._data)} on processor")


def main():

	print("=== Code Nexus - Data Stream ===\n")
	print("Initialize Data Stream...")
	stream = DataStream()
	numeric = NumericProcessor()
	text = TextProcessor()
	log = LogProcessor()
	data = [
		'Hello world',
		[3.14, -1, 2.71],
		[
			{'log_level': 'WARNING',
			'log_message': 'Telnet access! Use ssh instead'},
			{'log_level': 'INFO',
			'log_message': 'User wil is connected'},
		],
		42,
		['Hi', 'five'],
	]
	stream.print_processors_stats()
	print("\nRegistering Numeric Processor")
	stream.register_processor(numeric)
	print(f"\nSend first batch of data on stream: {data}")
	stream.process_stream(data)
	stream.print_processors_stats()
	print("\nRegistering other data processors")
	stream.register_processor(text)
	stream.register_processor(log)
	print("Send the same batch again")
	stream.process_stream(data)
	stream.print_processors_stats()
	print("\nConsume some elements from the data processors: Numeric 3, Text 2, Log 1")
	for _ in range(3):
		numeric.output()
	for _ in range(2):
		text.output()
	log.output()
	stream.print_processors_stats()
	

if __name__ == "__main__":
	main()