from fastapi import FastAPI
from pydantic import BaseModel, HttpUrl
from services.ScrapeService import generate_llmtxt
from fastapi.responses import StreamingResponse
import uvicorn 
from fastapi.middleware.cors import CORSMiddleware

class UrlRequest(BaseModel):
    url: HttpUrl 


app = FastAPI()

origins = [
    "http://localhost:3000",
    # You can add production domains here later (e.g., "https://my-frontend.com")
]

# 2. Add the CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"], # Allows POST, GET, OPTIONS, etc.
    allow_headers=["*"], # Allows all headers (like Content-Type)
)

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.post("/urls")
def scrape_url(url_request: UrlRequest):
    #call service
    return StreamingResponse(generate_llmtxt(url_request.url), media_type="text/plain")


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)