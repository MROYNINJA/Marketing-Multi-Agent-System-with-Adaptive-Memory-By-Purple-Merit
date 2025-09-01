# test_client.py
import requests, time

lead = {"leadId":"L10","message":"Interested in pricing and a demo"}
r = requests.post("http://127.0.0.1:8001/classifyLead", json=lead); print("Lead:", r.json())

if r.json().get("category") == "CampaignQualified":
    send = {"leadId": lead["leadId"], "channel":"email", "templateId":"tpl-A"}
    s = requests.post("http://127.0.0.1:8002/sendCampaign", json=send); print("Send:", s.json())
    job = s.json().get("jobId")

    time.sleep(2)
    resp = {"leadId": lead["leadId"], "event":"reply", "note":"Please schedule demo"}
    t = requests.post("http://127.0.0.1:8002/trackResponse", json=resp); print("TrackResponse:", t.json())

    a = requests.post("http://127.0.0.1:8003/analyzePerformance", json={"campaignId":"camp-1"})
    print("Optimization:", a.json())
