# 🎬 Video Prompt Generator — AI Agent

An AI-powered agent that reads a PDF containing video scene descriptions and automatically generates a cinematic video prompt optimized for Runway AI's Multi-Shot video generator.

---

## 🎯 What it does

Given a PDF file with text descriptions of video scenes, this agent:
1. Reads and extracts all text from the PDF
2. Analyzes all scenes to understand the overall story, mood and theme
3. Finds connections between consecutive scenes
4. Generates a single, optimized Runway AI Multi-Shot prompt
5. Saves the prompt to a text file ready to paste into Runway!

---

## 🧠 How it works
PDF File (scene descriptions)
│
▼
read_pdf tool
(extracts all text)
│
▼
Llama 3.3 70B
(analyzes scenes, finds connections, generates prompt)
│
▼
Runway AI Multi-Shot Prompt 🎬

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Programming language |
| Groq API | Fast AI inference |
| Llama 3.3 70B | AI model for prompt generation |
| pypdf | Reading and extracting text from PDF files |
| fpdf2 | Creating test PDF files |
| Runway AI | Video generation from prompt |

---

## 📁 Project Structure
video_prompt_generator/
├── agent.py              ← Main agent that generates video prompt
├── tools.py              ← PDF reader tool
├── create_test_pdf.py    ← Creates a sample test PDF
├── requirements.txt      ← All required packages
├── .gitignore            ← Files to ignore in GitHub
├── .env                  ← Your API key (NOT uploaded to GitHub)
└── video_prompt_output.txt ← Generated prompt (created after running)

---

## 🚀 Getting Started

### Step 1 — Clone the repository
```bash
git clone <your_repo_url>
cd video_prompt_generator
```

### Step 2 — Create a virtual environment
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Set your Groq API key
Get your free API key from https://console.groq.com

In PowerShell:
```bash
$env:GROQ_API_KEY="your_key_here"
```

### Step 5 — Run the agent
```bash
python agent.py
```

### Step 6 — Enter PDF path
Enter the path to your PDF file: test_scenes.pdf

### Step 7 — Copy the generated prompt
Open `video_prompt_output.txt` and paste the prompt into Runway AI's Multi-Shot app!

---

## 🧪 Testing with Sample PDF

To create a sample PDF with 10 test scenes:
```bash
python create_test_pdf.py
```
This creates `test_scenes.pdf` which you can use to test the agent!

---

## 📤 Example Output

**Input:** PDF with 10 beach/lighthouse scene descriptions

**Generated Prompt:**
A young woman on a serene beach at sunset, surrounded by
ocean waves, a lighthouse, and seagulls, under warm orange
to soft blue lighting, cinematic, photorealistic, smooth motion.

**Result:** A cinematic, photorealistic video generated on Runway AI! 🎬

---

## ⚠️ Important Notes

- Never share your `.env` file or API key with anyone!
- The `.env` file is automatically ignored by Git (`.gitignore`)
- Groq API is completely free — sign up at console.groq.com
- Runway AI gives 125 free credits on signup

---

## 🔮 Future Improvements

- Upgrade to multi-agent system for better analysis
- Support multiple video generators (Kling, Pika, Sora)
- Add prompt quality checker
- Add loop for prompt refinement
- Support image inputs along with text