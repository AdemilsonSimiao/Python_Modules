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


class ExportPlugin(typing.Protocol):
	def process_output(self, data: list[tuple[int, str]]) -> None:
		...

class CSVExportPlugin():
	def process_output(self, data: list[tuple[int, str]]) -> None:
		values = [value for _, value in data]
		print("CSV Output:")
		print(",".join(values))


class  JSONExportPlugin():
	def process_output(self, data: list[tuple[int, str]]) -> None:
		items = []
		for rank, value in data:
			safe_value = (
				value
				.replace("\\", "\\\\")
				.replace('"', '\\"')
				.replace("\n", "\\n")
			)
			items.append(f'"item_{rank}": "{safe_value}"')
		print("JSON Output:")
		print("{" + ", ".join(items) + "}")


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

	def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
		if nb <= 0:
			return
		for processor in self._processors:
			batch: list[tuple[int, str]] = []
			for _ in range(nb):
				if not processor._data:
					break
				batch.append(processor.output())
			if batch:
				plugin.process_output(batch)

def main():
	print("=== Code Nexus - Data Pipeline ===\n")
	print("Initialize Data Stream...\n")
	stream = DataStream()
	print("== DataStream statistics ==")
	print("No processor found, no data\n")
	print("Registering Processors\n")
	numeric = NumericProcessor()
	text = TextProcessor()
	log = LogProcessor()
	stream.register_processor(numeric)
	stream.register_processor(text)
	stream.register_processor(log)
	data = [
		'Hello world',
		[3.14, -1, 2.71],
		[
			{'log_level': 'WARNING', 'log_message': 'Telnet access! Use ssh instead'},
			{'log_level': 'INFO', 'log_message': 'User wil is connected'}
		],
		42,
		['Hi', 'five']
	]
	print(f"Send first batch of data on stream: {data}\n")
	stream.process_stream(data)
	stream.print_processors_stats()
	print("\nSend 3 processed data from each processor to a CSV plugin:")
	stream.output_pipeline(3, CSVExportPlugin())
	print("")
	stream.print_processors_stats()
	new_data = [
		21,
		['I love AI', 'LLMs are wonderful', 'Stay healthy'],
		[
			{'log_level': ' ERROR', 'log_message': '500 server crash'},
			{'log_level': 'NOTICE', 'log_message': 'Certificate expires in 10 days'}
		],
		[32, 42, 64, 84, 128, 168], 'World hello'
	]
	print(f"\nSend another batch of data: {new_data}\n")
	stream.process_stream(new_data)
	stream.print_processors_stats()
	print("\nSend 5 processed data from each processor to a JSON plugin:")
	stream.output_pipeline(5, JSONExportPlugin())
	print("")
	stream.print_processors_stats()

if __name__ == "__main__":
	main()