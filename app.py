import streamlit as st
from pawpal_system import Owner, Pet, Task, Scheduler

st.set_page_config(page_title="PawPal+", page_icon="🐾", layout="wide")

# Step 2: Manage Application Memory via st.session_state
if "owner" not in st.session_state:
    st.session_state.owner = Owner(name="Alex")

if "schedule_generated" not in st.session_state:
    st.session_state.schedule_generated = False

owner: Owner = st.session_state.owner

st.title("🐾 PawPal+ Pet Care Management")

# Sidebar: Form to Add a Pet
st.sidebar.header("Add a New Pet")
with st.sidebar.form("add_pet_form"):
    pet_name = st.text_input("Pet Name")
    pet_species = st.selectbox("Species", ["Dog", "Cat", "Bird", "Reptile", "Other"])
    submit_pet = st.form_submit_button("Add Pet")

    if submit_pet:
        if pet_name.strip():
            new_pet = Pet(name=pet_name.strip(), species=pet_species)
            owner.add_pet(new_pet)
            st.sidebar.success(f"Added {pet_name} ({pet_species})!")
        else:
            st.sidebar.error("Please enter a pet name.")

# Main Screen: Schedule Tasks & View Agenda
col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("Schedule a Task")
    pet_names = [p.name for p in owner.pets]

    if pet_names:
        with st.form("add_task_form"):
            selected_pet_name = st.selectbox("Select Pet", pet_names)
            task_desc = st.text_input("Task Description", placeholder="e.g., Morning Walk")
            task_time = st.text_input("Time (HH:MM format)", value="08:00")
            task_freq = st.selectbox("Frequency", ["Once", "Daily", "Weekly"])
            submit_task = st.form_submit_button("Add Task")

            if submit_task:
                if task_desc.strip():
                    selected_pet = next(p for p in owner.pets if p.name == selected_pet_name)
                    selected_pet.add_task(Task(description=task_desc.strip(), time=task_time, frequency=task_freq))
                    st.success(f"Task added for {selected_pet_name}!")
                else:
                    st.error("Please enter a task description.")
    else:
        st.info("👈 Add a pet using the sidebar to begin scheduling tasks.")

with col2:
    st.subheader("Build Schedule")
    st.caption("Click below to trigger the scheduling logic, detect conflicts, and sort tasks.")

    if st.button("Generate schedule"):
        st.session_state.schedule_generated = True

    if st.session_state.schedule_generated:
        all_tasks = owner.get_all_tasks()

        if all_tasks:
            # Check and display scheduling conflicts
            conflicts = Scheduler.detect_conflicts(all_tasks)
            if conflicts:
                for warning in conflicts:
                    st.warning(f"⚠️ {warning}")
            else:
                st.success("✅ No scheduling conflicts detected!")

            # Display sorted agenda
            sorted_tasks = Scheduler.sort_by_time(all_tasks)
            st.write("### Today's Sorted Schedule")
            
            # Formatted summary table
            table_data = [
                {
                    "Time": t.time,
                    "Description": t.description,
                    "Frequency": t.frequency,
                    "Status": "Completed" if t.completed else "Pending"
                }
                for t in sorted_tasks
            ]
            st.table(table_data)

            st.write("### Interactive Checklist")
            for idx, task in enumerate(sorted_tasks):
                col_box, col_info = st.columns([0.1, 0.9])
                is_done = col_box.checkbox("", value=task.completed, key=f"task_{idx}_{task.description}")
                if is_done and not task.completed:
                    task.mark_complete()
                    st.rerun()
                col_info.write(f"**{task.time}** — {task.description} *({task.frequency})*")
        else:
            st.info("No tasks to schedule yet! Add pets and schedule tasks first.")