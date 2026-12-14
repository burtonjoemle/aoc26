from pathlib import Path
import heapq

input_file_path_str: str = input("Provide the path to the input file: ")
input_file_path: Path = Path(input_file_path_str)

counts = {}
with input_file_path.open() as fh:
    for line in fh:
        stripped_line: str = line.strip()
        integer_line: int = int(stripped_line)
        integer_count = counts.get(integer_line, 0) + 1
        counts[integer_line] = integer_count

top = heapq.nsmallest(3, counts.items(), key=lambda item: item[1])
out = 1
for k, v in top:
    out *= k
print(top)
print(out)
