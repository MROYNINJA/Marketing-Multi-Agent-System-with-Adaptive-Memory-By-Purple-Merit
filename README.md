# Marketing Multi-Agent System (Prototype)

This folder contains prototype implementations of the three agents described in the AIML assessment:

- **Lead Agent** (port 8001): classifies incoming leads.
- **Engagement Agent** (port 8002): manages outreach and tracks responses.
- **Optimization Agent** (port 8003): analyzes campaign performance.

## How to Run
1. Create virtual environment
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # or .venv\Scripts\Activate.ps1 on Windows
   pip install -r requirements.txt
   ```

2. Start each agent in a separate terminal:
   ```bash
   python lead_agent.py
   python engagement_agent.py
   python optimization_agent.py
   ```

3. Test with curl:
   ```bash
   curl -X POST http://127.0.0.1:8001/classifyLead      -H "Content-Type: application/json"      -d '{"leadId":"L1","message":"Interested in pricing"}'
   ```

4. End-to-end simulation:
   ```bash
   python test_client.py
   ```

## Notes
- These prototypes are simplified for demo purposes.
- They align with the architecture and APIs described in the main Word document.
