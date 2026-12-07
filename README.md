# AI Study Assistant

A Gradio-based study chatbot powered by the Google Gemini API.

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

4. Set your Gemini API key in PowerShell (for this terminal session):

   ```powershell
   $env:GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
   ```

5. Start the app:

   ```powershell
   python app.py
   ```

## Security

Never commit your Gemini API key. For hosted deployments, add `GEMINI_API_KEY`
using the platform's Secrets or Environment Variables settings.
