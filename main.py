from pawpal_system import Owner, Pet, Task, Scheduler

def main():
    owner = Owner(name="Alex")
    
    dog = Pet(name="Milo", species="Dog")
    cat = Pet(name="Luna", species="Cat")
    
    owner.add_pet(dog)
    owner.add_pet(cat)
    
    dog.add_task(Task(description="Morning Walk", time="08:00", frequency="Daily"))
    dog.add_task(Task(description="Heartworm Pill", time="12:00", frequency="Monthly"))
    cat.add_task(Task(description="Feed Wet Food", time="08:00", frequency="Daily"))
    
    print("=" * 45)
    print(f"🐾 {owner.name}'s Pet Daily Schedule")
    print("=" * 45)
    
    for pet in owner.pets:
        print(f"\nPet: {pet.name} ({pet.species})")
        for task in pet.get_tasks():
            status = "[X]" if task.completed else "[ ]"
            print(f"  {status} {task.time} - {task.description} ({task.frequency})")
            
    print("\n--- Sorted Agenda ---")
    all_tasks = owner.get_all_tasks()
    sorted_tasks = Scheduler.sort_by_time(all_tasks)
    for t in sorted_tasks:
        print(f"  {t.time} -> {t.description}")
        
    print("\n--- Conflict Warnings ---")
    conflicts = Scheduler.detect_conflicts(sorted_tasks)
    if conflicts:
        for warn in conflicts:
            print(f"  ⚠️  {warn}")
    else:
        print("  No scheduling conflicts detected.")

if __name__ == "__main__":
    main()