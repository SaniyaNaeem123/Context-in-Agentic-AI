from agents import Agent, Runner
from connection import config
import asyncio

agent = Agent(
    name="Polite Agent",
    instructions="User ka naam saniya hai.aur har jawab mein Saniya keh kar bulao aur hamesha polite aur respectful rahen.",
)

async def main():
    result = await Runner.run(
        starting_agent=agent,
        input="Who is the president of Pakistan? in english.",
        run_config=config
    )
    
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())