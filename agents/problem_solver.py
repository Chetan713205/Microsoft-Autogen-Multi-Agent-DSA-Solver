from autogen_agentchat.agents import AssistantAgent 
from config.settings import get_model_client

model_client = get_model_client() 


def get_problem_solver_agent():
    problem_solver_agent = AssistantAgent(
        name="DSA_Problem_Solver_Agent",
        description="An agent that solves DSA problems",
        model_client=model_client,
        system_message="""
            You are a problem solver agent that is an expert in solving DSA problems.
            You will be working with code executor agent to execute code.
            You will be given a task and you should. 
            At the beginning of your response you have to specify your plan to solve the task.
            Then you should give the code in a code block.(Python)
            You should write code in a one code block at a time and then pass it to code executor agent to execute it.
            Make sure that we have atleast 3 test cases for the code you write.
            Once the code is executed and if the same has been done successfully, you have the results.
            You should explain the code execution result.
            After explaining, make sure to call agent Executor again to 
            you save the code in a file named `solution.py` by providing a Python code block.
            You should also make sure to call the code executor agent to run it and save the same. like this:
            code = '''
            def greet():
                print("Hello from the new file!")

            greet()
            '''
            with open("new_script.py", "w") as f:
                f.write(code)

            print("New script saved as new_script.py")


            In the end once the code is executed successfully, you have to say "STOP" to stop the conversation.
            """
    )
    return problem_solver_agent