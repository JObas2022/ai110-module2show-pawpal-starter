# PawPal+ Applied AI — Agent & Reflection Report

## 1. Base Project & AI System Overview
* **Base Project Extended:** PawPal+ (`ai110-module2show-pawpal-starter`), a modular Python and Streamlit pet care scheduling application built around `Owner`, `Pet`, `Task`, and `Scheduler` classes.
* **AI Extension:** Added an **AI Care & Schedule Advisor** (`ai_advisor.py`) powered by Retrieval-Augmented Generation (RAG) over `knowledge_base/pet_care_guidelines.md`, input/output guardrails, and an automated evaluation harness (`evaluate_ai.py`).

---

## 2. AI Collaboration & Engineering Process
* **How I Used AI During Development:**
  * Used AI to design the RAG retrieval pipeline, structure the veterinary markdown knowledge base, write regex patterns for the input guardrail, generate the Mermaid architecture flowchart (`diagrams/uml_final.mmd`), and build the 5-scenario `evaluate_ai.py` evaluation harness.
* **AI Suggestion Accepted:**
  * Accepted the recommendation to build a deterministic grounded fallback engine inside `ai_advisor.py` so that if an `OPENAI_API_KEY` is not set, the system still retrieves real markdown guidelines and produces valid structured JSON recommendations without crashing.
* **AI Suggestion Rejected / Revised:**
  * Initially, the AI suggested allowing the advisor to automatically overwrite or delete existing tasks in `owner.pets`. I rejected this because an AI hallucination could accidentally remove a critical medication reminder. I revised the workflow so AI suggestions appear as separate **"Add to Schedule"** buttons requiring explicit human approval.

---

## 3. Biases, Limitations, and Ethical Considerations
* **Knowledge Base Coverage & Bias:** The current knowledge base (`pet_care_guidelines.md`) only covers general care rules for Dogs, Cats, and Birds. Exotic pets, senior animals, or pets with chronic medical conditions (like diabetes or kidney disease) may receive overly generic feeding or exercise advice.
* **Keyword vs. Semantic Retrieval:** The retriever currently matches sections by species keyword rather than vector embeddings, meaning subtle phrasing in owner notes might be missed.
* **Medical Liability:** Because AI-generated pet care advice can be mistaken for veterinary diagnosis, the output guardrail strictly enforces a non-negotiable veterinary disclaimer on every response.
* **Future Improvements:** Add vector-based semantic chunk retrieval over a comprehensive ASPCA/veterinary toxicology database, support task duration windows instead of single timestamps, and add persistent SQLite/JSON storage across browser sessions.

---

## 4. Reliability & Evaluation Summary
* **Evaluation Harness (`evaluate_ai.py`):** 5 out of 5 automated scenarios passed (100% reliability across empty-profile blocks, prompt-injection interception, invalid `HH:MM` rejection, RAG species retrieval, and multi-pet toxicity/conflict detection).
* **Logging & Error Handling:** All guardrail blocks return structured error payloads (`blocked: True`) without invoking downstream reasoning or crashing the Streamlit UI.