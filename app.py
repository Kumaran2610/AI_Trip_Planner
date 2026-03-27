import os

from fastapi import FastAPI
from pydantic import BaseModel
from agent.agentic_workflow import GraphBuilder
from fastapi.responses import JSONResponse
import os


app = FastAPI()

class QueryRequest(BaseModel):
    Query: str

@app.post("/query")

async def Query_travel_agent(request: QueryRequest):
    
    try:
        print(Query)
        graph = GraphBuilder(model_provider="groq")
        react_app = graph()
        # react_app = graph.build_graph()

        png_graph = react_app.get_graph().draw_mermaid_png()
        with open("my_graph.png", "wb") as f: 
            f.write(png_graph)

        print(f"Graph saved as my_graph.png in {os.getcwd()}")
        # assumimg request is a pydantic object like : {"question" : "your text"}
        messages = {"messages" : [query.question]}
        output = react_app.invoke(messages) 

        # if the result is dict with messages key
        if isinstance(output, dict) and "messages" in output:
            final_output = output["messages"][-1].content # Last AI response
        else:
            final_output = str(output) # Fallback to string representation

        return{"answer" : final_output}
    except Exception as e:
        print(f"Error processing query: {e}")
        return JSONResponse(status_code=500, content={"error": str(0)})
