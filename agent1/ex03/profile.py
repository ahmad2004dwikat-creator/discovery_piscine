import os
import re
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "llama-3.1-8b-instant"
TEMPERATURE    = 0.3
MAX_TOKENS     = 400

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE         = os.path.join(SCRIPT_DIR, "index.html")
HTML_LABELED_PLACEHOLDER = "<!-- LABELED_CARDS -->"
HTML_PROSE_PLACEHOLDER   = "<!-- PROSE_CARDS -->"
CANDIDATES_FILE          = os.path.join(SCRIPT_DIR, "candidates.txt")
CANDIDATE_SEPARATOR      = "---"

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HR Dashboard</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Candidate Review</p>
            <h1 class="publication-name">HR Dashboard</h1>
            <p class="publication-tagline">Structured. Consistent. Reliable.</p>
        </div>
    </header>

    <main class="container">

        <h2 class="section-title">Labeled Format</h2>
        <div class="cards-grid">
            <!-- LABELED_CARDS -->
        </div>

        <h2 class="section-title">Plain Prose Format</h2>
        <div class="cards-grid">
            <!-- PROSE_CARDS -->
        </div>

    </main>

    <footer class="site-footer">
        <p>Agentic 1x0 &mdash; Follow the Rules &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print()
        print("  Open the .env file and set your real key:")
        print("    GROQ_API_KEY=your_actual_key")
        print()
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read candidates from file
# ============================================================

def load_candidates(filepath: str = CANDIDATES_FILE) -> list:
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as profile.py.")
        print(f"  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    profiles = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            profiles.append(clean)

    if not profiles:
        print()
        print(f"  [ERROR] No candidate profiles found in '{filepath}'.")
        print()
        sys.exit(1)

    return profiles


# ============================================================
# Generate HTML and write to file
# ============================================================

def format_cards(cards: list, label_offset: int = 1) -> str:
    html_cards = []
    for i, card_content in enumerate(cards, start=label_offset):
        lines = card_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
            for line in lines
        )
        html_cards.append(
            f'        <div class="card">\n'
            f'            <div class="card-number">Candidate {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )
    return "\n\n".join(html_cards)


def generate_html(labeled_cards: list, prose_cards: list,
                  html_file: str = HTML_OUTPUT_FILE) -> None:
    html = HTML_TEMPLATE
    html = html.replace(HTML_LABELED_PLACEHOLDER, format_cards(labeled_cards))
    html = html.replace(HTML_PROSE_PLACEHOLDER,   format_cards(prose_cards))

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(labeled_cards)} labeled + {len(prose_cards)} prose cards written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see both versions.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================

USER_PROMPT_TEMPLATE = """
Here is the candidate profile to summarize:

{candidate_profile}

Write a summary following the format defined in your instructions.
"""

SYSTEM_PROMPT_LABELED = """
You are an HR recruiter at a tech company using ATS software. Summarize each candidate using plain text only (no markdown symbols like ** or #) and follow this exact structure:
CANDIDATE: [Full Name] — [Current or Last Role]
SKILLS:
- [Skill 1]
- [Skill 2]
- [Skill 3]
VERDICT: [One-sentence recruiter verdict starting with SHORTLIST or PASS]

Rules:
- Use 3 bullet points maximum under SKILLS.
- Never invent or assume missing facts. If the profile is unknown or incomplete, write "Unknown — Incomplete Profile" for CANDIDATE, list "- Not provided" under SKILLS, and write "PASS: Incomplete profile with insufficient data for evaluation." for VERDICT.
- Never add greetings, extra labels, or commentary outside these fields.
"""

SYSTEM_PROMPT_PROSE = """
You are an HR recruiter at a tech company. Summarize each candidate in exactly 3 plain prose sentences covering:
1. The candidate's name, current or last role, and core experience.
2. Up to three key skills from their profile.
3. A final hiring recommendation clearly stating whether to shortlist or pass and why.

Rules:
- Write plain prose sentences only. Never use field labels (such as CANDIDATE, SKILLS, or VERDICT), colons as headers, bullet points, or markdown symbols.
- Never invent missing information. If the candidate profile is unknown or incomplete, state in 2 plain sentences that the candidate profile is incomplete with no verifiable skills or experience, and recommend passing due to insufficient data.
- Never add greetings or extra commentary.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    candidates = load_candidates()
    print(f"\n  Found {len(candidates)} candidate profile(s) in '{CANDIDATES_FILE}'.")
    print(f"  Generating labeled and prose versions ({len(candidates) * 2} API calls total)...\n")

    labeled_cards = []
    for i, profile in enumerate(candidates, start=1):
        print(f"  [Labeled] Processing candidate {i}/{len(candidates)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(candidate_profile=profile)
        labeled_cards.append(call_ai(SYSTEM_PROMPT_LABELED, user_prompt))

    prose_cards = []
    for i, profile in enumerate(candidates, start=1):
        print(f"  [Prose]   Processing candidate {i}/{len(candidates)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(candidate_profile=profile)
        prose_cards.append(call_ai(SYSTEM_PROMPT_PROSE, user_prompt))

    print()
    generate_html(labeled_cards, prose_cards)
