# PawPal+ Project Reflection

## 1. System Design

### Core Actions
1. **Add a Profile and Pet:** Let the user add their pet's name and type of animal so their daily routines stay organized in one place[cite: 1].
2. **Schedule and Track Tasks:** Let the user set up routines (like walks or feeding) with a set time, and check them off when they're done[cite: 1].
3. **View and Prioritize Daily Agenda:** Show the whole daily schedule in order and warn the user if two things are scheduled at the exact same time[cite: 1].

**a. Initial design**

- Briefly describe your initial UML design.
  - My UML design used four main classes: `Task`, `Pet`, `Owner`, and `Scheduler`. They fit together in a chain where an `Owner` has a list of `Pet` objects, each `Pet` has its own list of `Task` objects, and the `Scheduler` runs the logic on those tasks to keep them organized[cite: 1, 2].
- What classes did you include, and what responsibilities did you assign to each?
  - `Task`: Holds the routine's name, time, how often it repeats, and whether it's finished. It also has a method to mark it complete.
  - `Pet`: Stores the pet's name, animal type, and a list of their tasks.
  - `Owner`: Keeps track of all the pets an owner has and can grab all tasks across every pet.
  - `Scheduler`: Handles sorting the tasks by time, filtering out done/not done tasks, spotting conflicts, and resetting daily tasks.

**b. Design changes**

- Did your design change during implementation?
  - Yes, it did.
- If yes, describe at least one change and why you made it.
  - At first, I thought `Scheduler` would store its own list of tasks inside itself. But that made it annoying to sync up with Streamlit's session state. I changed `Scheduler` so its methods just take in a list of tasks, do the math or sorting, and spit the result back out. This made testing with pytest way simpler.

---

## 2. Scheduling Logic and Tradeoffs

**a. Constraints and priorities**

- What constraints does your scheduler consider (for example: time, priority, preferences)?
  - It looks at the 24-hour time (`HH:MM`), checks if two tasks have the exact same time, checks whether a task is already completed, and checks if a task repeats daily.
- How did you decide which constraints mattered most?
  - Time ordering and conflict checks mattered most because pet care is all about timing. If you give a pet medicine at the wrong time or schedule two things at once, that causes real problems, so the schedule has to be in the right order.

**b. Tradeoffs**

- Describe one tradeoff your scheduler makes.
  - My conflict checker only looks for exact matching times (like two tasks both at 8:00 AM) instead of tracking how many minutes a task actually takes.
- Why is that tradeoff reasonable for this scenario?
  - Most pet chores are quick things you do at a specific time (like feeding or giving pills) rather than two-hour events. Checking for matching times keeps the code simple, fast, and easy to debug without making things overcomplicated.

---

## 3. AI Collaboration

**a. How you used AI**

- How did you use AI tools during this project (for example: design brainstorming, debugging, refactoring)?
  - I used AI to help set up the Mermaid UML diagram syntax, build out the starting Python dataclass skeletons, write tests for pytest, and figure out how Streamlit buttons connect to my backend functions