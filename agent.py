import sys
import subprocess
import json

class ManusAgent:
    def __init__(self, task):
        self.task = task
        self.steps = []
        
    def generate_plan(self):
        print(f"Planning sub-tasks for: '{self.task}'")
        # Call Planner
        self.steps = [
            "Write script to scrape data",
            "Run script and verify result",
            "Analyze data using pandas"
        ]
        
    def execute_step(self, step):
        print(f"Executing step: {step}")
        if "Write script" in step:
            # Write a simple scraper script
            with open("scraper.py", "w") as f:
                f.write("print('Data scraped successfully!')")
            return 0, "scraper.py written"
        elif "Run script" in step:
            res = subprocess.run(["python3", "scraper.py"], capture_output=True, text=True)
            return res.returncode, res.stdout.strip()
        else:
            return 0, "No action required"
            
    def run(self):
        self.generate_plan()
        for step in self.steps:
            code, out = self.execute_step(step)
            if code != 0:
                print(f"FAILED on step '{step}'. Exception: {out}")
                return
            print(f"Success: {out}")
        print("All steps completed successfully!")

if __name__ == '__main__':
    agent = ManusAgent("Scrape webpage data")
    agent.run()
