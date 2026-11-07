from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class Task:
    description: str
    time: str  # Format: "HH:MM"
    frequency: str = "Once"  # "Once", "Daily", "Weekly"
    completed: bool = False

    def mark_complete(self) -> None:
        """Mark task as complete."""
        pass

@dataclass
class Pet:
    name: str
    species: str
    tasks: List[Task] = field(default_factory=list)

    def add_task(self, task: Task) -> None:
        """Add a task to the pet."""
        pass

    def get_tasks(self) -> List[Task]:
        """Return all tasks assigned to the pet."""
        pass

@dataclass
class Owner:
    name: str
    pets: List[Pet] = field(default_factory=list)

    def add_pet(self, pet: Pet) -> None:
        """Add a pet to the owner."""
        pass

    def get_all_tasks(self) -> List[Task]:
        """Return all tasks across every pet."""
        pass

class Scheduler:
    @staticmethod
    def sort_by_time(tasks: List[Task]) -> List[Task]:
        """Sort tasks chronologically."""
        pass

    @staticmethod
    def filter_by_status(tasks: List[Task], completed: bool) -> List[Task]:
        """Filter tasks by completion status."""
        pass

    @staticmethod
    def detect_conflicts(tasks: List[Task]) -> List[str]:
        """Detect tasks scheduled at the same time."""
        pass

    @staticmethod
    def complete_and_recur(task: Task) -> Optional[Task]:
        """Mark complete and return the next instance if recurring."""
        pass