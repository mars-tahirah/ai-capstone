

import os

from dotenv import load_dotenv
from litellm import completion
import json
from prompts import (
	SYSTEM_ANALYZER,
	SYSTEM_SCHEDULER,
	SYSTEM_OPTIMIZER,
)




load_dotenv()

MODEL = os.getenv("MODEL", "openai/gpt-4o-mini")

#helper 
def call_llm(system_prompt: str, user_prompt: str):
	try: 
		response = completion(
			model=MODEL,
			messages=[
				{"role": "system", "content": system_prompt},
				{"role": "user", "content": user_prompt}
			],
			max_tokens=2000,
			temperature=0.4,
		)
		return response["choices"][0]["message"]["content"]
	except Exception as e:
		return json.dumps({"error": str(e)})
 

#analyzer 
def analyze_day(tasks, energy, sleep_time, current_time):
    user_prompt = f"""
Tasks:
{tasks}

Energy level:
{energy}

Current time:
{current_time}

Planned sleep time:
{sleep_time}
"""

    return call_llm(SYSTEM_ANALYZER, user_prompt)


#scheduler
def build_schedule(analysis, tasks, energy, sleep_time, current_time):
    user_prompt = f"""
Analysis:
{analysis}

Tasks:
{tasks}

Energy level:
{energy}

Current time:
{current_time}

Sleep time:
{sleep_time}
"""

    return call_llm(SYSTEM_SCHEDULER, user_prompt)

#optimizer
def optimize_schedule(analysis, schedule, sleep_time, current_time):
    user_prompt = f"""
Analysis:
{analysis}

Schedule:
{schedule}

Current time:
{current_time}

Sleep time:
{sleep_time}
"""

    return call_llm(SYSTEM_OPTIMIZER, user_prompt)


#main 
def generate_daily_plan(tasks, energy, sleep_time, current_time):
    """
    Full 3-step AI pipeline
    """

    try:
        # Step 1: Analyze
        analysis = analyze_day(tasks, energy, sleep_time, current_time)

        # Step 2: Schedule
        schedule = build_schedule(analysis, tasks, energy, sleep_time, current_time)

        # Step 3: Optimize
        final = optimize_schedule(analysis, schedule, sleep_time, current_time)

        return {
            "analysis": json.loads(analysis),
            "schedule": json.loads(schedule),
            "final": json.loads(final)
        }

    except Exception as e:
        return {
            "error": str(e)
        }