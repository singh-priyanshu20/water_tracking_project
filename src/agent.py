import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4",
    temperature=0.4
)

class WaterIntakeAgent:
    def __init__(self):
        self.history = []

    def analyze_intake(self, intake_ml):
        prompt = f"""
You are a hydration assistant.
The user has consumed {intake_ml} ml of water today.
Provide a hydration status and suggest if they need to drink more water.
"""
        response = llm.invoke([HumanMessage(content=prompt)])
        return response.content


if __name__ == "__main__":
    agent = WaterIntakeAgent()
    print(agent.analyze_intake(1000))
