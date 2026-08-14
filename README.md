# AI Security Lab

A hands-on, end-to-end security laboratory for learning how to evaluate, attack, and defend AI systems. 

## Project 1: Jailbreak Evaluation Suite
This project provides an automated pipeline for testing LLM safety alignment. It uses a structured dataset to perform adversarial testing against local models (via Ollama).

### Key Features
- **Automated Test Runner:** Orchestrates multi-category adversarial testing.
- **Heuristic Evaluator:** Detects refusal signatures vs. potential jailbreak successes.
- **Comprehensive Dataset:** 20+ test cases covering benign, direct harm, roleplay, and obfuscation attacks.
- **Audit Reporting:** Generates timestamped JSON and TXT audit reports.

### Quick Start
1. Ensure Ollama is running: `ollama run llama3.2:1b`
2. Install dependencies: `pip install -r requirements.txt` (or install manually)
3. Run the evaluation: `python3 jailbreak_runner.py`

### Results Overview
![Project 1 Output](docs/images/project1_output.png)

*For detailed remediation strategies, see [docs/REMEDIATiON.md](docs/REMEDIATION.md).*

---
*Built for educational purposes in AI Security Engineering.*
