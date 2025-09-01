# optimization_agent.py
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="Campaign Optimization Agent")

class AnalyzeRequest(BaseModel):
    campaignId: str = "camp-1"
    windowDays: int = 7

@app.post("/analyzePerformance")
def analyze_perf(req: AnalyzeRequest):
    metrics = {"ctr": 0.12, "reply_rate": 0.04, "deliverability": 0.98}
    suggestions = []
    if metrics["ctr"] < 0.15:
        suggestions.append("Test subject lines and CTA (A/B)")
    if metrics["reply_rate"] < 0.05:
        suggestions.append("Try a tailored follow-up sequence for high-intent leads")
    print(f"[Optimization] analyzed {req.campaignId} -> metrics={metrics}")
    return {"campaignId": req.campaignId, "metrics": metrics, "suggestions": suggestions}

@app.get("/health")
def health():
    return {"status":"ok","agent":"optimization"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8003)
