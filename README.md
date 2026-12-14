# AI-System-Design-in-Practice-code


Code for the book *AI System Design in Practice* by Pranav Uikey. The story, the
labs and the projects follow QuickKart's support assistant, Nila.

## Setup

Python 3.10 or later. No GPU and no API key are needed.

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Work through the labs

Each lab folder has a `lab.py` starter whose functions raise `NotImplementedError`.
Complete them, then run:

    pytest labs/lab01_yardstick
    python labs/lab01_yardstick/lab.py

Without `--solution`, the tests check your own `lab.py`.

## Check the reference solutions

    pytest labs projects --solution

All tests should pass. Reference solutions are in each folder's `solution.py`.

## Layout

    labs/       one folder per chapter: lab.py (starter), solution.py, test file
    projects/   project_a_router, project_b_search, project_c_refunds,
                project_d_gate, final_nila (solution.py and tests)
    common/     llm.py, an optional connection to a real model

## Real model (optional)

    LLM_PROVIDER=ollama LLM_MODEL=llama3.2:1b python common/llm.py

Only the `fake` and `ollama` providers are included in this copy. See Appendix D.

## Notes

- Labs use offline stand-ins for models. They teach the system around the model.
- All people, products and prices are invented.
- Project B's document and question tables are elided in the book's appendix.
  `projects/project_b_search/solution.py` uses a small replacement set. Replace it
  with the full data to reproduce the book's numbers.
- Test and review everything before using it in a real system.
