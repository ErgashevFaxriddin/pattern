from datetime import datetime, timedelta
import os

start_date = datetime(2024, 1, 1)

# 1 = commit bor, 0 = yo‘q
grid = [
    [1,1,1,0,1,1,1],  # ustun 1
    [1,0,0,0,1,0,1],  # ustun 2
]

for col in range(len(grid)):
    for row in range(7):
        if grid[col][row] == 1:
            date = start_date + timedelta(days=col*7 + row)

            d = date.strftime("%Y-%m-%dT12:00:00")

            os.system(f'GIT_AUTHOR_DATE="{d}" GIT_COMMITTER_DATE="{d}" git commit --allow-empty -m "pixel"')