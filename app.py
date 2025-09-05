from agents import Agent, Runner, function_tool, RunContextWrapper
from connection import config
import asyncio
from dataclasses import dataclass

@dataclass
class UserInfo:
    name: str
    uid: int
    
    
@function_tool
async def fetch_user_age(wrapper: RunContextWrapper[UserInfo]) -> str:
    return f"User {wrapper.context.name} is 2O years old."

async def main():
    user_info = UserInfo(name="Saniya", uid=12345)
    
    agent = Agent[UserInfo](
        name="Assistant",
        instructions="Use fetch_user_age tool and always only say exactly what the tool return.",
        tools=[fetch_user_age]
    )    
    
    result = await Runner.run(
        starting_agent=agent,
        input="What is the age of the user?",
        context=user_info,
        run_config=config,
    )
    
    print(result.final_output)      
    
if __name__ == "__main__":
    asyncio.run(main())