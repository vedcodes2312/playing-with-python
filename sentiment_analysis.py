from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, HTMLResponse
from transformers import pipeline
import uvicorn

app = FastAPI()

# Load sentiment analysis pipeline
sentiment_analyzer = pipeline("sentiment-analysis")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    return """
    <html>
        <head>
            <title>Sentiment Analysis</title>
        </head>
        <body>
            <h1>Sentiment Analysis API</h1>
            <form action="/analyze" method="post">
                <textarea name="text" rows="4" cols="50" placeholder="Enter text here..."></textarea><br>
                <input type="submit" value="Analyze">
            </form>
        </body>
    </html>
    """

@app.post("/analyze")
async def analyze_sentiment(request: Request):
    form = await request.form()
    text = form.get("text")
    if not text:
        return JSONResponse(content={"error": "No text provided"}, status_code=400)
    
    result = sentiment_analyzer(text)
    return JSONResponse(content={"text": text, "sentiment": result})

# Properly run the app with uvicorn
if __name__ == "__main__":
    uvicorn.run("sentiment_analysis:app", host="127.0.0.1", port=8000, reload=True)


# in terminal ->    uvicorn "sentiment_analysis:app" --host 127.0.0.1 --port 8000 --reload
