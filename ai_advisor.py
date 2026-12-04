import os
import json
import re
from pathlib import Path
from typing import List, Dict, Any, Tuple
from pawpal_system import Owner, Pet, Task, Scheduler

GUIDELINES_PATH = Path("knowledge_base/pet_care_guidelines.md")


class GuardrailViolation(Exception):
    """Raised when user input or model output fails safety/validity checks."""
    pass


def validate_input(owner: Owner, user_note: str = "") -> Tuple[bool, str]:
    """Input Guardrail: Validates pet data, timestamps, and blocks off-topic/injection text."""
    if not owner or not owner.pets:
        return False, "Input Blocked: At least one pet must be registered before running AI analysis."

    # Block prompt injection or non-pet queries
    blocked_patterns = [
        r"ignore previous instructions",
        r"system prompt",
        r"write python code",
        r"hack",
        r"bypass"
    ]
    lowered_note = user_note.lower()
    for pattern in blocked_patterns:
        if re.search(pattern, lowered_note):
            return False, f"Input Guardrail Triggered: Detected disallowed instruction pattern ('{pattern}')."

    # Validate task time formats
    for task in owner.get_all_tasks():
        if not re.match(r"^([01]\d|2[0-3]):([0-5]\d)$", task.time):
            return False, f"Input Guardrail Triggered: Invalid time format '{task.time}' on task '{task.description}'. Use HH:MM."

    return True, "Valid input."


def retrieve_guidelines(species_list: List[str], kb_path: Path = GUIDELINES_PATH) -> List[str]:
    """RAG Retriever: Extracts relevant species and multi-pet sections from the knowledge base."""
    if not kb_path.exists():
        return ["General Rule: Ensure pets receive timely meals, fresh water, and spaced medications."]

    content = kb_path.read_text(encoding="utf-8")
    sections = content.split("\n## ")
    retrieved = []

    normalized_species = {s.strip().lower() for s in species_list}

    for section in sections[1:]:
        header = section.splitlines()[0].strip().lower()
        body = "## " + section.strip()

        if any(sp in header for sp in normalized_species):
            retrieved.append(body)
        elif "general multi-pet" in header and len(species_list) > 1:
            retrieved.append(body)

    if not retrieved:
        retrieved.append("## General Care\n- Maintain consistent feeding times, clean water, and vet-approved medication spacing.")

    return retrieved


def apply_output_guardrails(response_data: Dict[str, Any]) -> Dict[str, Any]:
    """Output Guardrail: Ensures structured keys exist and appends a mandatory veterinary disclaimer."""
    required_keys = ["summary", "risks", "recommended_tasks"]
    for key in required_keys:
        if key not in response_data:
            response_data[key] = [] if key != "summary" else "Schedule reviewed."

    disclaimer = "Disclaimer: AI recommendations are informational only and do not replace licensed veterinary advice."
    if disclaimer not in response_data.get("disclaimer", ""):
        response_data["disclaimer"] = disclaimer

    return response_data


def _build_structured_prompt(owner: Owner, retrieved_docs: List[str], user_note: str) -> str:
    """Builds a structured prompt grounding the LLM in retrieved guidelines and current schedule."""
    pet_summary = [f"{p.name} ({p.species})" for p in owner.pets]
    sorted_tasks = Scheduler.sort_by_time(owner.get_all_tasks())
    task_lines = [f"- {t.time}: {t.description} ({t.frequency})" for t in sorted_tasks] or ["No tasks scheduled yet."]

    return f"""You are PawPal+ AI, a specialized veterinary scheduling assistant.
Analyze the owner's pet schedule strictly using the Retrieved Veterinary Guidelines below.

Pets: {', '.join(pet_summary)}
Current Schedule:
{chr(10).join(task_lines)}
Owner Note: {user_note or 'None'}

Retrieved Veterinary Guidelines:
{chr(10).join(retrieved_docs)}

Return ONLY valid JSON with keys:
- "summary": short assessment string
- "risks": list of strings describing spacing, conflict, or missing-care risks
- "recommended_tasks": list of objects with keys "pet_name", "description", "time" (HH:MM), and "frequency"
"""


def _fallback_reasoning_engine(owner: Owner, retrieved_docs: List[str], user_note: str) -> Dict[str, Any]:
    """Deterministic grounded reasoning fallback when no external LLM API key is configured."""
    all_tasks = Scheduler.sort_by_time(owner.get_all_tasks())
    conflicts = Scheduler.detect_conflicts(all_tasks)
    risks = list(conflicts)
    recommendations = []

    for pet in owner.pets:
        pet_tasks_lower = [t.description.lower() for t in pet.get_tasks()]

        # Check meal coverage
        if not any("feed" in desc or "meal" in desc or "breakfast" in desc or "dinner" in desc for desc in pet_tasks_lower):
            risks.append(f"{pet.name} ({pet.species}) has no feeding task scheduled.")
            recommendations.append({
                "pet_name": pet.name,
                "description": f"Morning Feeding ({pet.species})",
                "time": "08:00",
                "frequency": "Daily"
            })

        # Species-specific grounded checks
        if pet.species.lower() == "dog":
            if not any("walk" in desc or "play" in desc for desc in pet_tasks_lower):
                risks.append(f"{pet.name} (Dog) is missing daily exercise (30-60 mins recommended by guidelines).")
                recommendations.append({
                    "pet_name": pet.name,
                    "description": "Afternoon Walk (30 mins)",
                    "time": "17:00",
                    "frequency": "Daily"
                })
        elif pet.species.lower() == "cat":
            if not any("water" in desc or "hydration" in desc for desc in pet_tasks_lower):
                recommendations.append({
                    "pet_name": pet.name,
                    "description": "Refresh Water & Wet Food",
                    "time": "08:30",
                    "frequency": "Daily"
                })

    if "chocolate" in user_note.lower() or "lily" in user_note.lower() or "lilies" in user_note.lower():
        risks.append("CRITICAL TOXICITY ALERT: Mentioned substance (chocolate/lilies) is toxic to pets per care guidelines.")

    summary = f"Analyzed {len(owner.pets)} pet(s) and {len(all_tasks)} task(s) using {len(retrieved_docs)} retrieved guideline section(s)."
    return {
        "summary": summary,
        "risks": risks,
        "recommended_tasks": recommendations
    }


def analyze_schedule_with_ai(owner: Owner, user_note: str = "") -> Dict[str, Any]:
    """End-to-end AI pipeline: Input Guardrail -> RAG Retrieval -> Reasoning -> Output Guardrail."""
    is_valid, message = validate_input(owner, user_note)
    if not is_valid:
        return {
            "blocked": True,
            "error": message,
            "retrieved_guidelines": [],
            "prompt_used": ""
        }

    species_list = [p.species for p in owner.pets]
    retrieved_docs = retrieve_guidelines(species_list)
    prompt = _build_structured_prompt(owner, retrieved_docs, user_note)

    raw_result = None
    api_key = os.getenv("OPENAI_API_KEY")

    if api_key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=api_key)
            completion = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                response_format={"type": "json_object"},
                temperature=0.2
            )
            raw_result = json.loads(completion.choices[0].message.content)
        except Exception:
            raw_result = None

    if raw_result is None:
        raw_result = _fallback_reasoning_engine(owner, retrieved_docs, user_note)

    safe_result = apply_output_guardrails(raw_result)
    safe_result["blocked"] = False
    safe_result["retrieved_guidelines"] = retrieved_docs
    safe_result["prompt_used"] = prompt
    return safe_result