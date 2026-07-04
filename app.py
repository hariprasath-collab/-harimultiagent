from fastapi import FastAPI,HTTPException
from ai import agent
from pydantic import BaseModel

app=FastAPI(title="HARI'S AGENT")

class chatrequest(BaseModel):
    request:str
class chatresponse(BaseModel):
    response:str

@app.post("/chatbot",response_model=chatresponse)
def chat(req:chatrequest):
    try:
          response=agent.invoke({
        "messages":[
            {
                "role":"user",
                "content":req.request
            }
        ]
    })
          
          print(response)
          return {
            "response": response["messages"][-1].content
        }
    except Exception as e:
         import traceback
         traceback.print_exc()
         raise HTTPException(status_code=500,detail=str(e))
  
            