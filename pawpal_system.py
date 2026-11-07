from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class Task:
    """Represents a single care activity for a pet."""
    description: str
    time: str  # 24-hour time "HH:MM"
    frequency: str = "Once"  # "Once", "Daily", "Weekly"
    completed: bool = False

    def mark_complete(self) -> None:
        """Mark this task as finished."""
        self.completed = True

@dataclass
class Pet:
    """Stores pet details and an assigned list of tasks."""
    name: str
    species: str
    tasks: List[Task] = field(default_factory=list)

    def add_task(self, task: Task) -> None:
        """Add a task to the pet's schedule."""
        self.tasks.append(task)

    def get_tasks(self) -> List[Task]:
        """Return all tasks assigned to this pet."""
        return self.tasks

@dataclass
class Owner:
    """Manages multiple pets and aggregates their tasks."""
    name: str
    pets: List[Pet] = field(default_factory=list)

    def add_pet(self, pet: Pet) -> None:
        """Register a new pet to the owner."""
        self.pets.append(pet)

    def get_all_tasks(self) -> List[Task]:
        """Collect all tasks across every registered pet."""
        all_tasks = []
        for pet in self.pets:
            all_tasks.extend(pet.tasks)
        return all_tasks

class Scheduler:
    """Provides utility methods to organize, filter, and check tasks."""

    @staticmethod
    def sort_by_time(tasks: List[Task]) -> List[Task]:
        """Sort tasks in chronological order using HH:MM format."""
        return sorted(tasks, key=lambda t: datetime.strptime(t.time, "%H:%M").time())

    @staticmethod
    def filter_by_status(tasks: List[Task], completed: bool) -> List[Task]:
        """Filter tasks by their completion status."""
        return [t for t in tasks if t.completed == completed]

    @staticmethod
    def detect_conflicts(tasks: List[Task]) -> List[str]:
        """Flag tasks scheduled at the exact same minute."""
        warnings = []
        seen = {}
        for t in tasks:
            if t.time in seen:
                warnings.append(f"Conflict detected at {t.time}: '{t.description}' conflicts with '{seen[t.time]}'.")
            else:
                seen[t.time] = t.description
        return warnings

    @staticmethod
    def complete_and_recur(task: Task) -> Optional[Task]:
        """Mark task complete; return a new instance if frequency is Daily."""
        task.mark_complete()
        if task.frequency.lower() == "daily":
            return Task(description=task.description, time=task.time, frequency="Daily")
        return None