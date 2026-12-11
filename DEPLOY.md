# Deploy CampusLingua on Render
1. Extract this archive. Upload the contents of CampusLingua_Deploy (including Dockerfile and render.yaml) to the root of a new GitHub repository. Do not upload API keys.
2. In Render, choose New > Blueprint, connect the repository, and select the branch containing render.yaml. Alternatively create a Web Service using Docker and set the environment variables manually.
3. Set AI_API_KEY to your Gemini API key from Google AI Studio. AI_PROVIDER defaults to gemini and AI_MODEL to gemini-2.5-flash; change the model if unavailable to your account.
4. Deploy and open the URL assigned by Render. Test /api/health and then translate an example. Health readiness only indicates that a key is configured, not that it is valid.
5. History is now browser-local, not shared across visitors. Avoid private student data. Public visitors can consume your AI quota; use a restricted demo or add authentication before wide distribution. Free hosting may sleep and requests may time out. Hosting availability and model access are not verified.
