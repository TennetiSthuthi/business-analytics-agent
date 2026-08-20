from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from agent import agent


app = FastAPI()


class QueryRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "Business Analytics Agent is running!"}


@app.post("/ask")
def ask_question(request: QueryRequest):

    result = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": request.question
            }
        ]
    })

    answer = result["messages"][-1].content

    return {
        "question": request.question,
        "answer": answer
    }


@app.post("/ask/stream")
def ask_question_stream(request: QueryRequest):

    def generate():

        result = agent.invoke({
            "messages": [
                {
                    "role": "user",
                    "content": request.question
                }
            ]
        })

        answer = result["messages"][-1].content

        yield answer

    return StreamingResponse(
        generate(),
        media_type="text/plain"
    )