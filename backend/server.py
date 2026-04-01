from fastapi import FastAPI
from pydantic import BaseModel, HttpUrl
from services.ScrapeService import generate_llmtxt
import uvicorn 


class UrlRequest(BaseModel):
    url: HttpUrl 


app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.post("/urls")
async def scrape_url(url_request: UrlRequest):
    #call service
    content = generate_llmtxt(url_request.url)
    return {
        "status": "success",
        "llm.txt": content
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)