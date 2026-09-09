import os
from flask import Flask, jsonify, render_template, request
from flask_cors import CORS
import requests

from langchain.agents import AgentExecutor, create_react_agent
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI

app = Flask(__name__)
CORS(app)

# --- Standard ReAct Prompt ---
REACT_PROMPT = """Answer the following questions as best you can. You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought:{agent_scratchpad}"""

prompt_template = PromptTemplate.from_template(REACT_PROMPT)

# --- Tool Factory ---
# We wrap the tool in a function so it can accept the dynamic API key from the frontend
def create_weather_tool(weather_api_key: str):
    @tool
    def get_weather_data(city: str) -> str:
        """Fetches the current weather data for a given city name."""
        if not weather_api_key:
            return "WeatherStack API key was not provided by the user."
        
        url = f"https://api.weatherstack.com/current?access_key={weather_api_key}&query={city}"
        try:
            response = requests.get(url, timeout=10)
            data = response.json()
            if "error" in data:
                return f"WeatherStack error: {data['error'].get('info', 'Unknown error')}"
            return str(data)
        except Exception as exc:
            return f"Failed to retrieve weather data: {str(exc)}"
    
    return get_weather_data

# --- Dynamic Agent Initialization ---
def get_agent_executor(gemini_key: str, weather_key: str):
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash",
        google_api_key=gemini_key,
        temperature=0.2,
    )
    
    # Initialize tools with the user's specific keys
    search_tool = DuckDuckGoSearchRun()
    weather_tool = create_weather_tool(weather_key)
    tools = [search_tool, weather_tool]
    
    agent = create_react_agent(
        llm=llm,
        tools=tools,
        prompt=prompt_template
    )
    
    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True,
        max_iterations=6
    )

# --- Routes ---
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    payload = request.get_json(silent=True) or {}
    user_query = payload.get("query", "").strip()
    
    # Extract the keys sent from the frontend
    gemini_key = payload.get("gemini_key", "").strip()
    weather_key = payload.get("weather_key", "").strip()

    if not user_query:
        return jsonify({"status": "error", "message": "Query cannot be empty."}), 400
    if not gemini_key:
        return jsonify({"status": "error", "message": "A Gemini API Key is required to run the agent."}), 400

    try:
        executor = get_agent_executor(gemini_key, weather_key)
        result = executor.invoke({"input": user_query})
        return jsonify({
            "status": "success",
            "output": result.get("output", "No response generated.")
        })
    except Exception as err:
        return jsonify({"status": "error", "message": str(err)}), 500

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    # debug=True enables auto-reloading and better error messages in your terminal
    app.run(host="0.0.0.0", port=port, debug=True)