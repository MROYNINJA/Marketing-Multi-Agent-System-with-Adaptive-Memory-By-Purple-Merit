# engagement_agent.py
from fastapi import FastAPI
from pydantic import BaseModel
import uuid, uvicorn
from typing import Dict, Any

app = FastAPI(title="Engagement Agent")

jobs = {}
responses = []

class SendCampaign(BaseModel):
    leadId: str
    channel: str = "email"
    templateId: str = None
    variables: Dict[str, Any] = {}

class ResponseEvent(BaseModel):
    leadId: str
    event: str
    note: str = None

@app.post("/sendCampaign")
def send_campaign(payload: SendCampaign):
    job_id = str(uuid.uuid4())[:8]
    jobs[job_id] = {"leadId": payload.leadId, "channel": payload.channel, "template": payload.templateId}
    print(f"[Engagement] queued job {job_id} for lead {payload.leadId} via {payload.channel}")
    return {"status":"accepted","jobId": job_id}

@app.post("/trackResponse")
def track_response(evt: ResponseEvent):
    responses.append(evt.dict())
    print(f"[Engagement] recorded response for {evt.leadId}: {evt.event}")
    return {"status":"recorded"}

@app.get("/health")
def health():
    return {"status":"ok","agent":"engagement","queued": len(jobs), "responses": len(responses)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8002)
