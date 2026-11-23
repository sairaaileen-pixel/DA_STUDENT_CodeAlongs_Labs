#!/usr/bin/env python3
"""Lab: Stress-Test Your Code: Timing & Efficiency
GitBook Quest 1.9: Lookups Matter

HOW TO RUN
    Open a terminal in this file's folder and run:
        python3 stress-test-timing-practice_STUDENT.py
    Or make it executable once:
        chmod +x stress-test-timing-practice_STUDENT.py
    and from then on run it directly:
        ./stress-test-timing-practice_STUDENT.py
    The first line, #!/usr/bin/env python3 (the "shebang"), is what
    makes ./ work. python3 <file> ignores it as a comment.

ANSWER EVERYTHING IN THIS FILE
    - Code goes under each step's banner.
    - Written answers go in # comments under each "# Your answer:"
      line.
    - Run the file after every change. It runs top to bottom, so a
      later step can use anything an earlier step made.

HINTS live in the worksheet (LiveLabOverview&Steps.md), collapsed
under each step. Open one only when you are stuck.

SUBMIT
    Commit this file (you may rename it stress-test-timing-practice.py) to your own data
    challenge repo, inside your Module 1 folder. Paste its direct GitHub URL
    into the LMS.
"""

# ===== Step 1: Generate Batches of Your Class at Three Sizes (10, 1,000, and 100,000) =====
# Any class works: your own from Day 15's lab, a new one, or the sample
# LibraryTool on today's slides.

import random  # Python's built-in module for random values

# Paste your class here (or the sample LibraryTool from the slides)

class LibraryTool:
    def __init__(self, tool_name, quantity_available, requires_inspection):
        self.tool_name = tool_name
        self.quantity_available = quantity_available
        self.requires_inspection = requires_inspection

    def is_available(self):
        return self.quantity_available > 0


def make_batch(size):

    tools = []

    for i in range(size):
        tools.append(LibraryTool(f"Tool{i}", random.randint(0, 5), random.choice([True, False])))
    
    return tools


small_batch = make_batch(10)
medium_batch = make_batch(1000)
large_batch = make_batch(100000)


# ===== Step 2: Write Two Searches Over That Batch - a Linear Scan and a Dict Lookup - and Confirm They Agree =====
# Same two functions Day 16's lecture wrote over SupplyItem - now over your
# own class and a much bigger batch.

def find_by_name_linear(tools, name):
   
    for tool in tools:
   
        if tool.tool_name == name:
            return tool
    return None 
    


def build_lookup(tools):
   
    return {tool.tool_name: tool for tool in tools}

lookup = build_lookup(large_batch)
print(find_by_name_linear(large_batch, "Tool99999").tool_name)
print(lookup.get("Tool99999").tool_name)
print(find_by_name_linear(large_batch, "NotThere"))
print(lookup.get("NotThere"))

# ===== Step 3: Put a Stopwatch on Both Searches at All Three Sizes and Record the Numbers =====
# Predict the pattern before running: which column should grow as size
# grows, and which should stay roughly flat?

import time  # Python's built-in module; time.perf_counter() is new

# Predict first: which time grows with size? Write it here:
# Linear search time (linear_time) will grow proportionally with batch size in O(n) worst-case time when searching for a missing target,
# while dictionary lookup time (dict_time) will stay roughly flat in O(1) average-case time regardless of batch size.

pairs = [
    (10, small_batch),
    (1000, medium_batch),
    (100000, large_batch)
]

for size, batch in pairs:
    lookup = build_lookup(batch)
    start = time.perf_counter()
    find_by_name_linear(batch, "NotThere")
    linear_time = time.perf_counter() - start

    start = time.perf_counter()
    lookup.get("NotThere")
    dict_time = time.perf_counter() - start

    print(size, linear_time, dict_time)

# Output:
# 10 1.5226000000034823e-05 2.6909999999435996e-06
# 1000 9.891299999997827e-05 1.0270000000422996e-06
# 100000 0.008113929999999936 3.1560000000041555e-06

# ===== Step 4: Answer Your Manager's Question in One Sentence, in Big-O Terms =====

# Your answer:
# From 1,000 to 100,000 records (100x the input), my linear scan grew from ~0.000099s to ~0.00811s (~82x, O(n)), while the dictionary lookup stayed around 0.000001-0.000003s (O(1) average-case), so the dictionary version holds up at 100,000 and the linear scan keeps slowing in proportion to size.

# ===== Step 5: Optional Stretch: Ask an AI How to Speed Up Your Linear Scan, Then Make It Prove It =====
# Stretch work only - beyond the core lab budget. Take it if you finish
# Steps 1-4 early. Same 'verify before trusting' habit from Module 0's
# AI-literacy lesson, now applied to a code-optimization claim instead of a
# chatbot fact claim.



# ===== Step 5: Optional Stretch: Ask an AI How to Speed Up Your Linear Scan, Then Make It Prove It =====

def find_by_name_linear_optimized(tools, name):
    return next((tool for tool in tools if tool.tool_name == name), None)

trials = 5
orig_times = []
opt_times = []

for _ in range(trials):
    start = time.perf_counter()
    find_by_name_linear(large_batch, "NotThere")
    orig_times.append(time.perf_counter() - start)

    start = time.perf_counter()
    find_by_name_linear_optimized(large_batch, "NotThere")
    opt_times.append(time.perf_counter() - start)

best_orig = min(orig_times)
best_opt = min(opt_times)
print(f"Size 100000 (best of {trials}) | Original: {best_orig:.6f}s | next(): {best_opt:.6f}s")

# Terminal output:
# Size 100000 (best of 5) | Original: 0.006086s | next(): 0.005955s

# Your answer:
# An AI suggested using next() with a generator expression to speed up the linear scan.
# In a best-of-5 test at 100,000 items (Original = 0.006086s vs. next() = 0.005955s), next() made no meaningful difference (~0.000131s / ~2% variance).
# Because the target is missing, next() still iterates through every element before returning None, so it stays O(n) and only a dictionary lookup (O(1) average-case) avoids linear growth.

# ----- Share Out -----
# Last 15 minutes, back together as a class. Bring:
#
# Bring your numbers, not a summary of them. Specifically:
# - Your timings at each batch size, for both searches. Everyone tested a
#   different class on a different laptop, so the raw numbers won't match -
#   put yours up anyway.
# - Which column changed as the batch grew, and which one didn't. - The
#   batch size where the difference stopped being something you had to
#   squint at.
# - Whether anything surprised you. A linear scan that looked suspiciously
#   flat is worth raising - say what you found out was going on.
# - If you tried the AI stretch: what it claimed, and whether your own
#   timings actually backed it up. "It was wrong" is a good answer if you
#   can show the number that proves it.
#
# Be ready for "why does that happen?" - the timings are evidence, and the
# explanation is what's being assessed.
#
# Be ready to answer "why did you do it that way?"

#  Your notes for the share out:
#
# 1. Raw Timings (Linear Search O(n) vs. Dictionary Lookup O(1) Average-Case, single run in Step 3):
#    - Input Size 10:      Linear Search = ~0.000015s (1.52e-5s) | Dictionary Lookup = ~0.000003s (2.69e-6s)
#    - Input Size 1,000:   Linear Search = ~0.000099s (9.89e-5s) | Dictionary Lookup = ~0.000001s (1.03e-6s)
#    - Input Size 100,000: Linear Search = ~0.008114s (8.11e-3s) | Dictionary Lookup = ~0.000003s (3.16e-6s)
#
# 2. Trends and Tipping Point:
#    - Linear Search grew noticeably as Input Size scaled from 1,000 to 100,000 (100x input size -> ~82x growth, O(n) Complexity).
#    - Dictionary Lookup stayed roughly flat (~0.000001s to ~0.000003s, O(1) Average-Case Complexity) across all three sizes.
#    - Tipping point: The gap was already around 100x at 1,000 records (~99 us vs. ~1 us), but at 100,000 records it shifts to milliseconds vs. microseconds (~8.11 ms vs. ~0.003 ms), where the difference is clearly noticeable instead of hidden in sub-millisecond noise.
#
# 3. Why It Happens & Why We Tested This Way:
#    - Searched for a missing target ("NotThere") to test the worst case; finding an early match would mask how Complexity behaves at scale.
#    - Linear Search steps through elements one by one in O(n), whereas Dictionary Lookup uses hash keys for O(1) Average-Case access regardless of Input Size.
#
# 4. AI Stretch Test (next() generator expression):
#    - AI suggested next() with a generator expression to speed up Linear Search.
#    - Best-of-5 results at 100,000 items (fastest of 5 trials, so lower than Step 3's single run): Original = 0.006086s vs. next() = 0.005955s (no meaningful difference; ~0.000131s / ~2% variance).
#    - Takeaway: Using next() still checks every element before returning None on a missing target, so it stays O(n) Complexity; only a Dictionary Lookup gives O(1) Average-Case speed as data scales.