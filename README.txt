This is a project for CMSC 389 in Spring 2024.  Group members: Andrew Cox and Justin Hughes.

Agent 1: main.py
Agent 2: main2.py

To run program:
python3 main.py
python3 main2.py

Note: There wasn't any specification for punishment if the robot leaves dirt for +50 steps, so I made it -2 on the performance.
What influences Performance: +10 for cleaning dirt, -2 for leaving a room, -2 if the dirt 'life' in a room exceeds 50 consecutive steps

Performance Test Cases
Agent 1 - Using 1000 Step Case test results (5 runs each):
Run 1: 3754
Run 2: 3522
Run 3: 3440
Run 4: 3420
Run 5: 3294

Agent 2 - Using 1000 Step Case test results (5 runs each):
Run 1: 5370
Run 2: 5286
Run 3: 4794
Run 4: 5254
Run 5: 5504

Git commands for every change:
git add file.txt
git commit -m "This is what I changed"
git pull
git push

To get new changes:
git pull

