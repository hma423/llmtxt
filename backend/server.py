import logging
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, HttpUrl
from services.ScrapeService import generate_llmtxt
from fastapi.responses import StreamingResponse
import uvicorn 
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger(__name__)

limiter = Limiter(key_func=get_remote_address)

class UrlRequest(BaseModel):
  url: HttpUrl
  ai_assisted: bool = False

app = FastAPI()
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

origins = [
  "http://localhost:3000",
  "https://llmtxt-iota.vercel.app"
]
app.add_middleware(
  CORSMiddleware,
  allow_origins=origins,
  allow_credentials=True,
  allow_methods=["*"], 
  allow_headers=["*"], 
)

@app.get("/")
def read_root():
  return {"Hello": "World"}

def safe_stream(generator):
  try:
    yield from generator
  except Exception as e:
    logger.error("Streaming error: %s", e)
    yield f"\n\n> Error: An unexpected error occurred during generation.\n"

@app.post("/urls")
@limiter.limit("3/minute")
def scrape_url(request: Request, url_request: UrlRequest):
  return StreamingResponse(safe_stream(generate_llmtxt(url_request.url, url_request.ai_assisted)), media_type="text/plain")

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)