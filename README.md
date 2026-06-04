

# 🛡️ FocusGuard AI

## Section 1 — Project Title and Description

**FocusGuard AI** is an AI-powered daily planning application that helps users structure their day and avoid doomscrolling on social media by generating optimized, realistic schedules.

It is designed for students and individuals who struggle with procrastination and distraction from apps like TikTok, Instagram, and YouTube Shorts.

---

## Section 2 — Problem Statement

Many users struggle with poor time management and often fall into unstructured free time that leads to doomscrolling and procrastination. Traditional to-do lists do not adapt to user energy levels or time constraints.

FocusGuard AI solves this by using AI to analyze tasks, generate structured schedules, and actively reduce idle time that leads to distraction.

---

## Section 3 — Technology Stack

* **Language:** Python 3.10+
* **UI Framework:** Streamlit
* **AI Framework:** LiteLLM
* **AI Model:** OpenAI GPT-4o-mini 
* **Environment Management:** python-dotenv
* **Data Handling:** JSON, Python built-in libraries

---

## Section 4 — Setup Instructions

1. Clone the repository:

   ```bash
   git clone <https://github.com/mars-tahirah/ai-capstone>
   cd ai-capstone
   ```

2. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create environment file:

   ```bash
   cp .env.example .env
   ```

5. Add your API key inside `.env`:

   ```
   OPENAI_API_KEY=your_api_key_here
   MODEL=openai/gpt-4o-mini
   ```

6. Run the application:

   ```bash
   streamlit run app.py
   ```

---

## Section 5 — Usage Examples

### Example 1

**Input:**

* Tasks:

  * Finish assignment
  * Go gym
  * Buy groceries
* Energy Level: Medium
* Sleep Time: 23:00

**Output:**

* Risk Level: High
* AI Insight: Afternoon contains high distraction risk
* Schedule:

  * 09:00–11:00 → Finish assignment (Focus)
  * 11:00–11:30 → Break
  * 11:30–12:30 → Gym (Reward block)

---

### Example 2

**Input:**

* Tasks:

  * Study AI
* Energy Level: Low
* Sleep Time: 22:30

**Output:**

* Risk Level: Medium
* AI Insight: Light workload may lead to doomscrolling
* Schedule:

  * 18:00–19:00 → Study AI (Focus)
  * 19:00–19:30 → Walk / Rest (Anti-doomscroll activity)

---

## Section 6 — Known Limitations

* The AI may occasionally generate schedules that require minor adjustments for real-world timing accuracy.
* Output quality depends on the consistency of the LLM response format (JSON structure must be enforced strictly).

---

## Section 7 — Future Improvements

* Add calendar integration (Google Calendar sync)
* Track user productivity patterns over time
* Improve personalization using historical behavior data

---

