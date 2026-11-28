# Late-Stage Arithmetic Slips in LLMs



\# Late-Stage Arithmetic Slips in LLMs



Early-stage research project measuring arithmetic slips in LLM multi-step math (simplex method), with exact reference solutions.



\## Status

Pilot stage. No claims about model reliability yet: 2 manual pilot responses so far.



\## What exists

\- `generator.py`: random 2-variable LPs with exact fractional answers, cross-checked with SciPy

\- `grader.py`: labels a response as correct / late\_slip / wrong\_solution\_consistent / other\_error / unparsed

\- `simplex\_reference.py`: exact simplex tableaus at every step

\- `tableau\_check.py`: lists wrong cells in a model's final tableau

\- `responses/`: raw pilot responses and `NOTES.md` (model details, observations)



\## Pilot observations (n=2, ChatGPT app, model details unverified)

Both responses had a correct final answer but contained wrong cells in the final tableau (1 and 2 cells). This is anecdotal; the project aims to measure how often this happens.



\## Run

&#x20;   pip install sympy scipy numpy pandas pytest

&#x20;   python generator.py

&#x20;   pytest

