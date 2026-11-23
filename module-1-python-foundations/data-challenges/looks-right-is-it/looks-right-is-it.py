#!/usr/bin/env python3
"""Looks Right. Is It?: see DataChallengeOverview&Steps.md for the steps."""

DATA_FILE = "timesheet_hours.csv"  # edit the filepath with the data

with open(DATA_FILE) as f:
    lines = f.read().splitlines()


# ===== Day 1 =====

# What does one row represent?
# One employee's work log for a single day (employee_id,name,day,hours,rate).

# Which fields hold numbers, and which hold text?
# - employee_id, name, and day are text (string).
# - hours whole numbers (integer).
# - rate decimal numbers (float).

# What already looks wrong, missing or inconsistent?
# Me and my group did not find something wrong with the dataset at first sight.


# Step 1: Follow the TypeError in `weekly_hours()` Back to Its Cause

def add_hours(total, hours):
    # print(repr(hours))  # temporary debug print
    return total + hours


def weekly_hours(lines, emp_id):
    total = 0
    for row in lines[1:]:
        parts = row.split(",")
        if parts[0] == emp_id:
            total = add_hours(total, int(parts[3]))
    return total


print("Rosa Alvarez, weekly hours:", weekly_hours(lines, "E101"))

# Exceeds: Step 1 test call — fails before fix (TypeError on 'Mon' + 0), passes after (returns 40)

assert weekly_hours(lines, "E101") == 40, "Step 1 failed: expected 40 hours for E101"

# Step 1, answer 1:
# Rosa's weekly hours (E101) by hand: 8 * 5 = 40 hours.

# Step 1, answer 2:
# - The last line of a traceback shows the exception type and message explaining why Python stopped.
# - Each block above it shows a file, line number, function name, and code line in the call chain (reading bottom-up traces from where Python gave up back to callers).
# - Learned from Day 10 traceback notes and reading call stacks bottom-up.

# Step 1, answer 3:
# The traceback ended inside add_hours() on `return total + hours` (TypeError), while the real bug was in weekly_hours() reading `parts[2]` (the day column as a string) instead of `int(parts[3])` (the hours column as an integer).


# Step 2: Trace the ZeroDivisionError Back to the Hand-Typed Staff List

def days_worked(lines, emp_id):
    days = 0
    for row in lines[1:]:
        if row.split(",")[0] == emp_id:
            days = days + 1
    return days


staff = []
for row in lines[1:]:
    emp_id = row.split(",")[0]
    if emp_id not in staff:
        staff.append(emp_id)


# Exceeds: Step 2 test — fails before fix if any ID in `staff` is missing from the CSV (e.g., "E106"), passes after

csv_ids = {row.split(",")[0] for row in lines[1:]}
missing_from_csv = [emp_id for emp_id in staff if emp_id not in csv_ids]
assert not missing_from_csv, f"Step 2 failed: staff IDs not found in CSV: {missing_from_csv}"       


# Exceeds: Warn if staff count differs from expected 5 employees

if len(staff) != len(csv_ids):
    print(f"WARNING: expected {len(csv_ids)} employees, found {len(staff)}")

print("employees in the file:", len(staff))

# Step 2, answer 1:
# Employees counted by eye in the CSV: 5 (E101, E102, E103, E104, E105).

# Step 2, answer 2:
# 3 lines printed before the crash (E101, E102, E103), and it stopped on E106 with ZeroDivisionError.

# Step 2, answer 3:
# The crash happens at ('hours / days'), but the real bug is above it in the hand-typed staff list ("E106" instead of "E104"), which gives "E106" 0 days and triggers ZeroDivisionError when dividing.

# ===== Day 2 =====

# Step 3: Find Why Four of the Five Weekly Hour Totals Are Wrong

records = []
for row in lines[1:]:
    emp_id, name, day, hours, rate = row.split(",")
    records.append({"id": emp_id, "name": name, "day": day,
                    "hours": int(hours), "rate": float(rate)})

employee_ids = []
for r in records:
    if r["id"] not in employee_ids:
        employee_ids.append(r["id"])

for emp in employee_ids:
    total = 0
    # print("starting", emp, "total is", total)
    name = ""
    for r in records:
        if r["id"] == emp:
            name = r["name"]
            total = total + r["hours"]
    print(emp, name, "| weekly hours:", total)

    


# Exceeds: Test call for Step 3 fix (fails before fix because total accumulates across employees)
assert total == 44, f"Expected last employee total to be 44, got {total}"
# Re-check: all 5 employee weekly hour totals match hand-counted values (40, 46, 32, 38, 44).

# Step 3, answer 1:
# Hand-counted hours: Rosa (E101) = 40 (8*5); Mei (E103) = 32 (6+7+8+6+5).

# Step 3, answer 2:
# Before each employee's count, `total` held the running sum from previous employees (0, 40, 86, 118, 156) because `total = 0` was placed outside the outer `for emp in employee_ids:` loop instead of inside it.

# Step 3, answer 3:
# Rosa is first so `total` starts at 0 and reaches 40; Priya is last so `total` keeps accumulating every employee's hours up to 200 (the whole staff's weekly total).


# Step 4: Fix Two Overtime Bugs That Overpay the Firm by $1,810 a Week

def weekly_pay(hours, rate):
    if hours > 40:
        return (40 * rate) + ((hours - 40) * rate * 1.5)
    return hours * rate


owed_overtime = 0
payroll = 0.0
for emp in employee_ids:
    total = 0
    name = ""
    rate = 0.0
    for r in records:
        if r["id"] == emp:
            name = r["name"]
            rate = r["rate"]
            total = total + r["hours"]
    if total > 40:
        owed_overtime = owed_overtime + 1
    pay = weekly_pay(total, rate)
    payroll = payroll + pay
    print(f"{name:16} {total:3} hrs  ${pay:>9,.2f}")

print("employees owed overtime:", owed_overtime)
print(f"TOTAL PAYROLL: ${payroll:,.2f}")

# Exceeds: Step 4 test calls — fail before fix, pass after
assert weekly_pay(40, 24.00) == 960.00, "Step 4 failed on 40-hour week"
assert weekly_pay(46, 31.50) == 1543.50, "Step 4 failed on 46-hour overtime week"
assert owed_overtime == 2, f"Expected 2 overtime employees, got {owed_overtime}"
assert round(payroll, 2) == 5845.50, f"Unexpected total payroll: {payroll}"
# Re-check: all 5 printed weekly pays ($960.00, $1,543.50, $896.00, $836.00, $1,610.00) and total payroll ($5,845.50) match hand calculations.



# Step 4, answer 1:
# Hand worked weekly pay (all 5 employees for Exceeds):
# - Rosa Alvarez (E101, 40 hrs @ $24.00): 40 * 24.00 = $960.00
# - Darnell Pierce (E102, 46 hrs @ $31.50): 40 * 31.50 + 6 * 31.50 * 1.5 = $1,543.50
# - Mei Tanaka (E103, 32 hrs @ $28.00): 32 * 28.00 = $896.00
# - Samuel Okafor (E104, 38 hrs @ $22.00): 38 * 22.00 = $836.00
# - Priya Raman (E105, 44 hrs @ $35.00): 40 * 35.00 + 4 * 35.00 * 1.5 = $1,610.00

# Step 4, answer 2:
# I found 2 logic bugs:
# 1) Overtime-on-all-hours bug on `return hours * rate * 1.5` (and `if hours >= 40:`) inside `weekly_pay(hours, rate)`:
# Multiplied all hours by 1.5x instead of paying straight time on the first 40 hours and 1.5x only on hours over 40.
# Fix: Changed `if hours >= 40: return hours * rate * 1.5` to `if hours > 40: return (40 * rate) + ((hours - 40) * rate * 1.5)`.
# 2) Overtime-boundary (`>=` vs `>`) bug on `if total >= 40:` inside the `for emp in employee_ids:` loop:
# Counted 40 hours as overtime instead of requiring strictly more than 40 hours (`total > 40`).
# Fix: Changed `if total >= 40:` to `if total > 40:` on the line right before `owed_overtime = owed_overtime + 1`.

# Step 4, answer 3:
# Rosa's 40-hour week is the only case where `>= 40` and `> 40` disagree (Mei is under 40 for both, and Darnell and Priya are over 40 for both), so her week is the only one that makes the overtime headcount come out 3 instead of 2 when `total >= 40` is used.
