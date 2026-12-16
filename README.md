ECHO — Team 6

First-year Basics of AI project: Multi-Language Campus Translator & Simplifier.

Windows setup

Install Python 3.11+ and Node.js 20.19+ or 22.12+. Extract the ZIP and open its folder in VS Code. Open two terminals.

Terminal 1 (PowerShell):

cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env

Set GROQ_API_KEY in backend/.env. Default model: openai/gpt-oss-20b. Optional OpenRouter and Gemini fallbacks. Never commit .env. Quotas apply.

.\.venv\Scripts\python.exe -m uvicorn main:app --reload --host 127.0.0.1 --port 8000

Terminal 2 (from project root):

cd frontend
npm install
npm run dev

Open http://localhost:5173 . API documentation: http://127.0.0.1:8000/docs . For macOS/Linux use python3 and .venv/bin/python instead of the Windows executable and cp instead of Copy-Item.

Architecture

React -> Vite local proxy -> FastAPI -> one model call for language detection, translation, simplification and glossary. Quick mode is the default. Verified mode adds an independent review and may revise the translation; manually verifying an existing result reviews it without generating it again. The system returns concise linguistic evidence and verification findings, not private chain-of-thought. The UI shows completed stages after the response, not live progress. Verification is fallible; failed reviews are explicitly flagged. No institutional policy database is included.

Demo and privacy

Try the cases in TEST_CASES.md. Use Chrome or Edge for optional voice features; browser support and mixed-language recognition vary. Voice language is selected manually. Text is sent to the configured provider; history is stored unencrypted locally. Do not enter confidential data. This is a single-user localhost prototype without authentication, not a production campus deployment. History can be cleared in the UI. No API key is bundled.

Viva

NLP: model-based language identification, code mixing and readability simplification. Prompt engineering: task-specific structured prompts and staged translation. Agentic loop: independent review with feedback-driven retry, bounded to avoid infinite loops. SQLite persists results. The verifier uses the same model, so it can share the translator’s errors; human review is still needed.
