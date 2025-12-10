from autogen_ext.auth.azure import AzureTokenProvider
from autogen_ext.models.openai import AzureOpenAIChatCompletionClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("AZURE_OPENAI_API_KEY") 
azure_endpoint = os.getenv("ENDPOINT_URL")
azure_model = os.getenv("DEPLOYMENT_NAME")
api_version=os.getenv("OPENAI_VERSIION")


def get_model_client():
    model_client = AzureOpenAIChatCompletionClient(
        model=azure_model,
        azure_endpoint=azure_endpoint,
        api_key=api_key,
        api_version=api_version
    )
    return model_client 