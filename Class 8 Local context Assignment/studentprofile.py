from agents import Agent , RunContextWrapper , trace , Runner , function_tool
from pydantic import BaseModel
from connection import config
import rich
import asyncio

class StudentProfile(BaseModel):
    student_id : str
    student_name : str
    current_semester : int
    total_courses : int

student = StudentProfile(
    student_id="STU-456",
    student_name="Hassan Ahmed",
    current_semester= 4,
    total_courses= 5

)

@function_tool
def get_student_profile(wrapper: RunContextWrapper[StudentProfile]):
    return f'The Student detail is{wrapper.context}'

Student_Profile_agent= Agent(
    name= "Student profile agent",
    instructions="You are a helpful assistant ,always call the tool to get student profile information",
    tools=[get_student_profile]

)

async def main():
    result = await Runner.run(
        Student_Profile_agent,
        'Give all information of student',
        run_config= config,
        context= student  #local context


)
    rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
