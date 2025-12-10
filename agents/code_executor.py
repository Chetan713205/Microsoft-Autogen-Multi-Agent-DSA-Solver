from autogen_agentchat.agents import CodeExecutorAgent
from config.docker_executor import get_docker_executor

docker = get_docker_executor()

def get_code_executor_agent(): 
    """
    Function to create code executor agent.
    This agent is responsible for executing codes
    It will work with the problem solver agent to execute codes.
    """
    docker = get_docker_executor()
    code_executor_agent=CodeExecutorAgent(
        name="CodeExecutorAgent",
        code_executor=docker
    )
    return code_executor_agent, docker