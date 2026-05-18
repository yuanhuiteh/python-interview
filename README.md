# TEH YUAN HUI INTERVIEW

Small Streamlit chat UI that sends messages to a local backend API at `http://localhost:4000/chat`.

## What this app does

- Shows a chat interface in Streamlit
- Sends each message to a local API
- Displays the assistant reply
- Optionally shows the latest raw JSON response from the API

## Project files

- `app.py`: main Streamlit app
- `requirements.txt`: Python dependencies

## Prerequisites

- Python 3 installed
- A backend API running at `http://localhost:4000/chat`

This app was checked in this folder with Python `3.14.3`.

## Quick start with the existing `.venv`

The `.venv` in this folder works with `python -m ...`, but the direct wrapper scripts like `.venv/bin/streamlit` are stale because the project was moved to a new path.

Run:

```bash
cd "/Users/acechoong/Desktop/TEH/Pyhton Web"
./.venv/bin/python -m streamlit run app.py
```

Then open:

```text
http://localhost:8501
```

## Clean setup from scratch

If you want a fresh environment, run:

```bash
cd "/Users/acechoong/Desktop/TEH/Pyhton Web"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Backend requirement

This frontend expects a local API at:

```text
http://localhost:4000/chat
```

The request body sent by the app is:

```json
{
  "query": "your message",
  "user_key": "test_user_1245",
  "tenant_id": 4
}
```

If the backend is not running, the UI will show an API error message in the chat.

## How to use

1. Start the backend on port `4000`.
2. Start Streamlit with one of the commands above.
3. Open `http://localhost:8501`.
4. Type a message in the chat box.
5. Use `Show Latest Postman Message` to inspect the latest raw JSON response.

## Troubleshooting

### `./.venv/bin/streamlit` fails

Use this instead:

```bash
./.venv/bin/python -m streamlit run app.py
```

### Port `8501` is already in use

Run Streamlit on another port:

```bash
./.venv/bin/python -m streamlit run app.py --server.port 8502
```

### API call fails

Check that:

- your backend is running on port `4000`
- the `/chat` endpoint exists
- the backend accepts JSON `POST` requests
