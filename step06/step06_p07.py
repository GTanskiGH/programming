# Name: Grant Tanski
# Date: 2026-12-14
# Program: Count the passing scores
# Description: Uses a list of scores and counts how many are >= 70.

count = 0
scores = [88, 64, 92, 71, 55, 79, 100]

for i in range(len(scores)):
    if scores[i] >= 70:
        count = count + 1
    else:
        count = count

print(f"{count} of {len(scores)} are passing.")