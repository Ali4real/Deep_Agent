# Deep Agent

A collaborative multi-agent system for research and professional writing, powered by advanced language models and integrated web search capabilities.

---

## Getting Started

1. **Clone the repository:**
   ```sh
   git clone https://github.com/yourusername/deep_agent.git
   cd deep_agent
   ```

2. **Install required packages:**
   ```sh
   pip install -r requirements.txt
   ```

3. **Configure environment variables:**
   - Create a `.env` file in the project root directory.
   - Add your API keys:
     ```
     DEEPSEEK_API_KEY=your_deepseek_api_key
     Gemini_API_KEY=your_gemini_api_key
     ```

4. **Launch the application:**
   ```sh
   python main.py
   ```

---

## Sample Queries

- "What breakthroughs have occurred in quantum computing recently?"
- "Summarize the effects of AI on healthcare, including references."
- "Compare renewable energy policies in Europe versus the United States."
- "Generate a professional report on climate change patterns."

---

## Agent Overview

- **Helping Agent:**  
  Serves as the entry point, manages task planning, requests clarification, and delegates to the planner.

- **Planning Agent:**  
  Decomposes queries into actionable steps, formulates execution plans, and passes tasks to the web search agent.

- **Web Search Agent:**  
  Conducts web searches, collects relevant data, verifies sources, and forwards findings to the writing agent.

- **Professional Writer:**  
  Crafts detailed, high-quality reports using the information provided.

- **Premium Professional Writer:**  
  Enhances reports with source validation, conflict analysis, synthesis, and citations for premium users.

---

## Agent Collaboration

Agents interact through a structured handoff mechanism:
- Tasks are delegated to specialized agents based on requirements.
- Handoffs ensure each agent contributes according to its expertise.
- Integrated tools (such as web search) support information gathering.
- The final response is synthesized and delivered to the user.