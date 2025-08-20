import asyncio
from connection import config
from agents import Agent, RunContextWrapper, trace, Runner, function_tool
from pydantic import BaseModel
import rich

class AccountInfo(BaseModel):
    account_number: str
    customer_name: str
    account_balance: float
    account_type: str

Account_details = AccountInfo(
    account_number="ACC-789456",
    customer_name="Fatima Khan",
    account_balance=75500.50,
    account_type="savings")

@function_tool
def get_Bank_account_details(wrapper: RunContextWrapper[AccountInfo]):
    return f'The bank account details is {wrapper.context}'

Bank_account_agent = Agent(
    name = "Bank account Agent",
    instructions="You are a helpful assistant, always call the tool to get bank account details",
    tools=[get_Bank_account_details]
)

async def main():
    result = await Runner.run(
        Bank_account_agent, 
        'Give me account number and also tell me customer name', 
        run_config=config,
        context = Account_details #Local context
        )
    rich.print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())