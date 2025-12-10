import asyncio
import streamlit as st
from team.dsa_team import get_dsa_team_and_docker
from config.docker_utils import start_docker_container, stop_docker_container 
from autogen_agentchat.messages import TextMessage
from autogen_agentchat.base import TaskResult

st.title("</>👨🏼‍💻📊🗃️ DSA SOLVER")
st.write("Enter the problem statement and we will solve it for you")
task = st.text_input("Enter the problem statement")

async def run(team, task, docker):
    await start_docker_container(docker)
    async for message in team.run_stream(task=task):
        if isinstance(message, TextMessage):
            st.write(msg:= f"{message.source} : {message.content}")
            yield msg
        elif isinstance(message, TaskResult):
            st.write(msg:= f"Stop Reason: {message.stop_reason}")
            yield msg

    print("Task Completed")
    await stop_docker_container(docker)

if st.button("Run"):
    st.write("Running...")
    team, docker = get_dsa_team_and_docker()

    async def collect_messages():
        async for message in run(team, task, docker):
            if isinstance(message, str):
                st.markdown(message) 
            elif isinstance(message, TaskResult):
                st.markdown(f"Stop reason : {message.stop_reason}") 
            
    asyncio.run(collect_messages())