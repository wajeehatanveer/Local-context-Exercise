from agents import Agent, Runner, function_tool , trace, RunContextWrapper
from pydantic import BaseModel
from connection import config
import asyncio
import rich

class LibraryBook(BaseModel):
    book_id: str
    book_title: str
    author_name: str
    is_available: bool

library_book = LibraryBook(
    book_id="BOOK-123",
    book_title="Python Programming",
    author_name="John Smith",
    is_available= True
)

@function_tool
def get_books_info(wrapper: RunContextWrapper[LibraryBook]):
    return f'The book detail is {wrapper.context}'

Library_books_agent = Agent(
    name = "Library books Agent",
    instructions="You are a helpful assistant, always call the tool to get bank account details",
    tools=[get_books_info]
)

async def main():
    result = await Runner.run(
        Library_books_agent, 
        'Give me book title', 
        run_config=config,
        context = library_book #Local context
        )
    rich.print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())