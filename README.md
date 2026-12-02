# Autonomous GitHub PR Code Reviewer

## Run locally on Windows

1. Configure `GITHUB_TOKEN` in the project-root `.env` file. Keep the token on the backend; do not put it in frontend code.
2. Install and start Ollama, then download the configured model:

   ```powershell
   ollama pull llama3.2
   ```

3. Build the dashboard:

   ```powershell
   cd frontend
   npm install
   npm run build
   cd ..
   ```

4. Start the FastAPI application from the project root:

   ```powershell
   .\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
   ```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) for the dashboard or [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) for the API docs. The dashboard calls the existing `POST /review` endpoint and displays results from that response; it does not show demo review statistics.

To develop the React UI, run `npm run dev` from `frontend`. The Vite server is separate during development; rebuild with `npm run build` for FastAPI to serve the UI from port 8000.