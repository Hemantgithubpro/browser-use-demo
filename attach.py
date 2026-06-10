import os
from dotenv import load_dotenv

from browser_use import Agent, Browser
# from browser_use.browser.browser import Browser
from browser_use.llm import ChatGoogle

load_dotenv()

browser = Browser(
    cdp_url="http://127.0.0.1:9222"
)

llm = ChatGoogle(
    model="gemini-2.5-flash",
    api_key=os.getenv("GEMINI_API_KEY")
)

agent = Agent(
    # task="Continue working on currently opened tab",
    # task="scroll to the bottom of the page.",
    # task="check the currently opened tab and extend bid to 17 jun",
    browser=browser,
    llm=llm
)

agent.run_sync()