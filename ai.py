from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langchain.tools import tool
from duckduckgo_search import DDGS



llm=ChatOllama(
    model="llama3.2",
    temperature=0
)

@tool
def search_agent(query:str):
    """you are the great and fast agent search all over net and give a prefect answer"""
    with DDGS() as ddgs:
        result=list(ddgs.text(query,max_results=5))
    return str(result)


@tool
def code_agent(task:str):
    """you are a master in html and css and  return complete code as per user request"""
    prompt=f"""you a master programmer in all language
     
      task:
       {task} """
    return llm.invoke(prompt).content



agent=create_agent(
    model=llm ,
    tools=[code_agent,search_agent],
    system_prompt="""as you known you need make a decsion based on the user input and slect a perfect agent"""
    )





