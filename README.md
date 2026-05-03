# Corporate AI Assistant Demo

Simple Streamlit chatbot UI that routes all user prompts through a local AI Prompt Firewall API before returning a response.

## What this demo does

- Provides a chat interface using Streamlit.
- Sends each user message to a firewall endpoint: `http://localhost:8000/v1/proxy`.
- Blocks unsafe prompts and shows a security alert message.
- Displays safe responses returned by the backend.
- Keeps chat history in Streamlit session state.

## Project structure

```
chatbot-demo/
├── samplebot.py
├── vim/                  # Python virtual environment (already present)
└── README.md
```

## Requirements

- Linux/macOS/Windows
- Python 3.10+
- A running firewall backend at `http://localhost:8000/v1/proxy`

Python packages used by the app:

- `streamlit`
- `requests`

## Quick start

From the project root:

1. Activate the virtual environment:

```bash
source vim/bin/activate
```

2. (Optional) Install dependencies if needed:

```bash
pip install streamlit requests
```

3. Start the Streamlit app:

```bash
streamlit run samplebot.py
```

4. Open the local URL shown in terminal (usually `http://localhost:8501`).

## Firewall API contract expected by this UI

### Request

`POST /v1/proxy`

```json
{
  "user_id": "employee_demo_01",
  "prompt": "<user text>"
}
```

### Response (safe)

```json
{
  "is_safe": true,
  "ai_response": "<assistant response>",
  "analysis": "optional"
}
```

### Response (blocked)

```json
{
  "is_safe": false,
  "analysis": "Prompt blocked due to policy violation"
}
```

## Configuration

In `samplebot.py`, update this value if your firewall service runs elsewhere:

```python
FIREWALL_URL = "http://localhost:8000/v1/proxy"
```

## Troubleshooting

- **Connection error to firewall**: Ensure your backend container/service is running on port `8000`.
- **`ModuleNotFoundError`**: Re-activate venv and reinstall dependencies.
- **App starts but no responses**: Check backend logs and verify JSON schema matches the contract above.

## Notes

- This repo contains the chat UI only.
- Security detection and AI generation are handled by the external firewall/backend service.