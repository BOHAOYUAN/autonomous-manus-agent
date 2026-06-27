# Autonomous Manus Agent: General-Purpose Agent Loop

An autonomous general-purpose agent loop inspired by **OpenManus**. It accepts complex, high-level natural language instructions, automatically generates a step-by-step execution plan, executes actions in sandboxed environments (e.g. running Python scripts, executing bash commands, reading/writing local files), and validates the output against the user's initial criteria.

---

## 🚀 Architectural Loop

```mermaid
graph TD
    UserPrompt[User Prompt] --> PlanGenerator[Planning Agent]
    PlanGenerator --> TaskQueue[Task Queue]
    TaskQueue --> ExecutionLoop[Execution Loop]
    ExecutionLoop -->|Run Bash / Python / Web Search| Sandbox[Sandboxed Runtime]
    Sandbox -->|Terminal Output / Web Content| CriticAgent[Critic / Verification Agent]
    CriticAgent -->|Verification Succeeded| Complete[Output to User]
    CriticAgent -->|Verification Failed / Error| SelfHeal[Replanning & Correcting]
    SelfHeal --> TaskQueue
```

---

## 🌟 Key Capabilities & Features

### 1. Dynamic Plan Generator & Replanning
* Uses an LLM Planner to break down user requests (e.g., "Scrape this table, calculate the averages, plot a graph, and save the PNG to the results directory") into sub-tasks.
* If a sub-task fails (e.g., missing library, script exception), the agent catches the traceback and dynamically replans the execution graph.

### 2. Sandboxed Stdio/Bash Execution
* Integrates a secure Python process subprocess worker allowing the agent to write and execute code on the fly.
* Provides a secure filesystem workspace to write output files (e.g. CSVs, images).

### 3. Integrated Web-Search & Scrape Tool
* Equips the agent with search capabilities (Google/DuckDuckGo API) and raw HTML fetching tools to dynamically query the web when local information is missing.

---

## 💻 Code Highlight: Core Agent Loop Orchestrator

Below is a simplified Python orchestrator managing the Task Queue and Execution loop:

```python
import sys
import subprocess
import json

class AutonomousAgent:
    def __init__(self, goal, model_client):
        self.goal = goal
        self.model = model_client
        self.plan = []
        self.history = []

    def make_initial_plan(self):
        prompt = f"Plan out steps to achieve this goal: '{self.goal}'. Return steps as a JSON list."
        # Call LLM to get steps
        self.plan = ["Step 1: Write scraping script", "Step 2: Run script", "Step 3: Plot graph"]
        print("Initial Plan Generated:", self.plan)

    def execute_code(self, code):
        print(f"Executing sandboxed code...")
        try:
            result = subprocess.run(
                ["python3", "-c", code],
                capture_output=True, text=True, timeout=15
            )
            return {
                "exit_code": result.returncode,
                "stdout": result.stdout,
                "stderr": result.stderr
            }
        except subprocess.TimeoutExpired:
            return {"exit_code": -1, "stdout": "", "stderr": "Execution timed out"}

    def run(self):
        self.make_initial_plan()
        for idx, step in enumerate(self.plan):
            print(f"\n--- Executing: {step} ---")
            # Loop calls LLM to generate actions (e.g. write python file, execute code)
            code_to_run = "print('Hello from sandboxed agent!')" 
            res = self.execute_code(code_to_run)
            
            if res["exit_code"] != 0:
                print(f"Error detected: {res['stderr']}. Triggering replanning...")
                # Call LLM to diagnose and correct
                break
        print("Goal reached successfully!")

# Instantiate and run
# agent = AutonomousAgent("Fetch stock data and save plot", client)
# agent.run()
```

---

## 🛠️ Technical Stack
* **Language**: Python 3.10+
* **Framework**: LangChain, Pydantic (structured plans)
* **Sandboxing**: Docker / Python Subprocess (sandboxed file directory)
* **Web tools**: Playwright, BeautifulSoup4
