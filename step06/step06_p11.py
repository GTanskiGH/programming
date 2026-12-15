# Name: Grant Tanski
# Date: 2026-12-14
# Program: Sort Both Ways
# Description: Use list of times. Print from fast to slow, slow to fast, and original.

times = [48, 52, 45, 50, 47]

print(f"Fastest first: {sorted(times)}")
print(f"Slowest first: {sorted(times, reverse=True)}")
print(f"Original: {times}")