# WireWise AI – Streamlit App

Local electrical assistant for analyzing:
- Motor nameplates
- Electrical sketches
- VSDs (Variable Speed Drives)
- Gearboxes (oil recommendations + service intervals)

Uses **Ollama** with **llava** (vision) and **llama3.2** (text).

## Prerequisites

1. Install [Ollama](https://ollama.com)
2. Pull the models:
   ```bash
   ollama pull llava
   ollama pull llama3.2
   ```
3. Make sure Ollama is running (`ollama serve` or just open the Ollama app)

## Install & Run

```bash
pip install -r requirements.txt
streamlit run wirewise_app.py
```

Open the URL shown (usually http://localhost:8501).

## Usage

1. Upload a clear photo of a nameplate, sketch, VSD screen, or gearbox.
2. Use the quick buttons or type your own question.
3. Get short, direct answers.

## Notes

- Works fully offline once models are downloaded.
- Best results with well-lit, high-contrast photos.
- You can switch models in the sidebar.
