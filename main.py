import os
from dotenv import load_dotenv

from browser_use import Agent
from browser_use.llm import ChatGoogle

load_dotenv()

llm = ChatGoogle(
    model="gemini-3.5-flash",
    api_key=os.getenv("GEMINI_API_KEY")
)

agent = Agent(
    task="Open github and search for browser-use repo",
    llm=llm,
    
)



agent.run_sync()