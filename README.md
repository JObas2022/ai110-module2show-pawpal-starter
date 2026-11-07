# PawPal+ (Module 2 Project)

You are building **PawPal+**, a Streamlit app that helps a pet owner plan care tasks for their pet.

## Scenario

A busy pet owner needs help staying consistent with pet care. They want an assistant that can:

- Track pet care tasks (walks, feeding, meds, enrichment, grooming, etc.)
- Consider constraints (time available, priority, owner preferences)
- Produce a daily plan and explain why it chose that plan

Your job is to design the system first (UML), then implement the logic in Python, then connect it to the Streamlit UI.

## What you will build

Your final app should:

- Let a user enter basic owner + pet info
- Let a user add/edit tasks (duration + priority at minimum)
- Generate a daily schedule/plan based on constraints and priorities
- Display the plan clearly (and ideally explain the reasoning)
- Include tests for the most important scheduling behaviors

## Getting started

### Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Suggested workflow

1. Read the scenario carefully and identify requirements and edge cases.
2. Draft a UML diagram (classes, attributes, methods, relationships).
3. Convert UML into Python class stubs (no logic yet).
4. Implement scheduling logic in small increments.
5. Add tests to verify key behaviors.
6. Connect your logic to the Streamlit UI in `app.py`.
7. Refine UML so it matches what you actually built.

## 🖥️ Sample Output

=============================================
🐾 Alex's Pet Daily Schedule
=============================================

Pet: Milo (Dog)
  [ ] 08:00 - Morning Walk (Daily)
  [ ] 12:00 - Heartworm Pill (Monthly)

Pet: Luna (Cat)
  [ ] 08:00 - Feed Wet Food (Daily)

--- Sorted Agenda ---
  08:00 -> Morning Walk
  08:00 -> Feed Wet Food
  12:00 -> Heartworm Pill

--- Conflict Warnings ---
  ⚠️  Conflict detected at 08:00: 'Feed Wet Food' conflicts with 'Morning Walk'.
```

## 🧪 Testing PawPal+

```bash
# Run the full test suite:
pytest

# Run with coverage:
pytest --cov
```

Sample test output:

```
# Paste your pytest output here
```

## 📐 Smarter Scheduling

> Fill in once you've implemented scheduling logic.

- **Sorting Logic (`Scheduler.sort_by_time()`):** Organizes all pet care activities chronologically using 24-hour time (`HH:MM`).
- **Conflict Detection (`Scheduler.detect_conflicts()`):** Warns the owner when multiple routines share the identical scheduled minute.
- **Filtering Logic (`Scheduler.filter_by_status()`):** Filters tasks by completion status.
- **Recurring Tasks (`Scheduler.complete_and_recur()`):** Automatically schedules a fresh task instance when a daily routine is finished.

## 📸 Demo Walkthrough

1. **Add Pets:** Open the Streamlit sidebar and register pets (e.g., Milo the Dog, Luna the Cat).
2. **Schedule Tasks:** Select a pet from the dropdown, input a description (e.g., "Morning Walk"), set the time (e.g., "08:00"), and choose a recurrence frequency.
3. **View Sorted Agenda & Conflict Alerts:** Review the consolidated schedule in chronological order. If two tasks share the same time, a warning banner appears at the top.
4. **Complete Tasks:** Check off a task box to mark it complete.

### Sample CLI Demo Output
```text
=============================================
🐾 Alex's Pet Daily Schedule
=============================================

Pet: Milo (Dog)
  [ ] 08:00 - Morning Walk (Daily)
  [ ] 12:00 - Heartworm Pill (Monthly)

Pet: Luna (Cat)
  [ ] 08:00 - Feed Wet Food (Daily)

--- Sorted Agenda ---
  08:00 -> Morning Walk
  08:00 -> Feed Wet Food
  12:00 -> Heartworm Pill

--- Conflict Warnings ---
  ⚠️  Conflict detected at 08:00: 'Feed Wet Food' conflicts with 'Morning Walk'.
```

## Testing PawPal+
Run the automated test suite using pytest:
```bash
python -m pytest
```

### Test Results
```text
========================================== test session starts ==========================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.7.0
rootdir: C:\Users\Jerry\ai110-module2show-pawpal-starter
plugins: anyio-4.15.1
collected 5 items

test\test_pawpal.py .....                                                                          [100%]

=========================================== 5 passed in 0.04s ===========================================

```
**Confidence Level:** 5/5 stars. All core scheduling, time ordering, conflict flags, and state mutations pass automated verification.


**Screenshot or video** *(optional)*: <!-- Insert a screenshot or link to a demo video here -->
