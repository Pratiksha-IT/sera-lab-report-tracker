from fastapi import FastAPI

app = FastAPI(title="Sera")

@app.get("/health")
def health():
    return {"status": "Sera is running"}

@app.get("/about")
def about():
    return {"message": "Sera : Lab Report Trend Tracker. It's a tool to track report and not a medical advisor. "}
