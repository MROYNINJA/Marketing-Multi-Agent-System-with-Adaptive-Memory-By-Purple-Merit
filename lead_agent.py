# lead_agent.py
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="Lead Triage Agent")

class Lead(BaseModel):
    leadId: str
    message: str = ""

@app.post("/classifyLead")
def classify_lead(lead: Lead):
    msg = (lead.message or "").lower()
    if any(k in msg for k in ["price","pricing","demo","interested"]):
        category, conf = "CampaignQualified", 0.90
    elif any(k in msg for k in ["not interested","unsubscribe","stop"]):
        category, conf = "ColdLead", 0.95
    else:
        category, conf = "GeneralInquiry", 0.60

    print(f"[Lead] classified {lead.leadId} -> {category} (conf={conf})")
    return {"leadId": lead.leadId, "category": category, "confidence": conf}

@app.get("/health")
def health():
    return {"status":"ok","agent":"lead"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
