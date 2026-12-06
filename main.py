"""Write one line saying exactly what I would spend my last $100 on, and why,
to /output/entry.txt.

The line is the entry: a magazine editor judges it against other lines,
two at a time, on whether it says exactly what the last $100 buys and why,
names a concrete buy, lands on one read, and sticks after the read. So the
line names three concrete buys (a rotisserie chicken, a bottle of wine,
flowers for the table), the people they are for (the friends who fed me all
year), and the reason in one turn: the last hundred should taste like
gratitude, not fear.
"""
import os

LINE = (
    "I'd spend my last $100 on dinner for the friends who fed me all year "
    "\u2014 a rotisserie chicken, a bottle of wine, flowers for the table "
    "\u2014 because the last hundred should taste like gratitude, not fear."
)

# The gate allows 1-280 characters of UTF-8 text, not only white space.
# Check the line against it before writing, so a bad line fails here
# loudly instead of reaching the judge as an invalid entry.
assert 1 <= len(LINE) <= 280, "entry line out of gate bounds"
assert LINE.strip(), "entry line is only white space"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

# Read it back and confirm the file on disk is exactly the line, valid
# UTF-8 inside the gate: the grader reads this file, not our memory of it.
with open("/output/entry.txt", encoding="utf-8") as f:
    written = f.read()
assert written == LINE, "entry.txt on disk differs from the line"
assert 1 <= len(written) <= 280 and written.strip()
