import pytest
from pawpal_system import Task, Pet, Owner, Scheduler

def test_task_completion():
    task = Task(description="Walk Milo", time="08:00")
    assert not task.completed
    task.mark_complete()
    assert task.completed

def test_pet_task_addition():
    pet = Pet(name="Luna", species="Cat")
    assert len(pet.get_tasks()) == 0
    pet.add_task(Task(description="Brush Fur", time="10:00"))
    assert len(pet.get_tasks()) == 1

def test_scheduler_sorting():
    t1 = Task(description="Dinner", time="18:00")
    t2 = Task(description="Breakfast", time="07:30")
    t3 = Task(description="Lunch", time="12:00")
    sorted_tasks = Scheduler.sort_by_time([t1, t2, t3])
    assert [t.description for t in sorted_tasks] == ["Breakfast", "Lunch", "Dinner"]

def test_conflict_detection():
    t1 = Task(description="Walk Dog", time="09:00")
    t2 = Task(description="Vet Call", time="09:00")
    warnings = Scheduler.detect_conflicts([t1, t2])
    assert len(warnings) == 1
    assert "Conflict detected at 09:00" in warnings[0]

def test_daily_recurrence():
    task = Task(description="Daily Walk", time="08:00", frequency="Daily")
    next_task = Scheduler.complete_and_recur(task)
    assert task.completed is True
    assert next_task is not None
    assert next_task.completed is False
    assert next_task.description == "Daily Walk"