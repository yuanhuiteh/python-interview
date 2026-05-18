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

## Setup and Run Instructions

1. **Clone the repository and navigate into the directory**:
   ```bash
   git clone https://github.com/yuanhuiteh/python-interview.git
   cd python-interview
   ```

2. **Create and activate a virtual environment**:
   - **Mac/Linux**:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
   - **Windows**:
     ```bash
     python -m venv .venv
     .venv\Scripts\activate
     ```

3. **Install the dependencies**:
   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Run the Streamlit application**: 
   ```bash
   streamlit run app.py
   ```

5. **Open in browser**:
   Streamlit should automatically open your default browser. If not, navigate to:
   ```text
   http://localhost:8501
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

### `streamlit: command not found` fails

Make sure you have activated your virtual environment and installed the requirements.
If it still fails, you can try running it through python directly:

```bash
python -m streamlit run app.py
```

### Port `8501` is already in use

Run Streamlit on another port:

```bash
streamlit run app.py --server.port 8502
```

### API call fails

Check that:

- your backend is running on port `4000`
- the `/chat` endpoint exists
- the backend accepts JSON `POST` requests
