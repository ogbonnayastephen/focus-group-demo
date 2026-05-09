# Synthetic Focus Group — AI Copy Optimizer

Paste any marketing copy and let a panel of AI personas score it, 
critique it, and rewrite it until every reader approves.

Built by Zicky (Ogbonnaya Isaac Stephen) — Growth Manager & PMM.

---

## What it does

Runs your copy through a loop:
1. Each persona scores your copy 1–5 and gives their objection
2. Claude rewrites the copy to fix every objection
3. Scores again — repeats until all personas clear 4.5/5 or max iterations hit

---

## Setup

**1. Clone the repo**
git clone https://github.com/YOUR_USERNAME/focus-group-demo.git
cd focus-group-demo

**2. Install dependencies**
pip install anthropic python-dotenv

**3. Add your API key**
Create a .env file in the root folder:
ANTHROPIC_API_KEY=your_key_here

Get your key at: https://console.anthropic.com

---

## Customize your personas

Edit the files inside the /personas folder.
Each .md file is one focus group member.
Add up to as many as you need — one file per persona.

---

## Run it

python run.py

---

## Swap your copy

Edit newsletter.md with whatever copy you want to test.
Save the file. Run again.

---

## Want the no-code version?

Try the interactive browser tool here: [link to your artifact]

---

Built during a LinkedIn live demo on synthetic focus groups.
Follow for more: https://linkedin.com/in/ogbonnayastephen# focus-group-demo
