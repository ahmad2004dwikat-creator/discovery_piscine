
# SKILLS.md — HR Recruiter

## System Prompt Observations

**Test A result (everything in one message):**
"Hello! Here is a summary for Alice Martin: Alice Martin is a seasoned marketing professional with 5 years of hands-on experience in the field. She brings strong expertise in SEO, copywriting, and project management, making her a well-rounded candidate for marketing roles. Let me know if you need any further details!"

**Test B result (with system prompt):**
"Alice Martin has five years of experience in marketing. Her core competencies include SEO, copywriting, and project management. She presents a solid background for structured marketing operations."

**Why the system prompt approach is more reliable:**
Separating behavioral rules into the system prompt isolates permanent formatting constraints from individual candidate data, preventing conversational filler and random structural variations. Across 47 profiles, this guarantees every summary follows the exact same length and plain-text structure required by ATS software and the hiring committee.

## Chosen Approach
Using a dedicated system prompt establishes a persistent contract that governs tone, length, and formatting before any candidate profile is read. Unlike single-message prompts where the model improvises structure on every run, a system prompt ensures consistent, predictable summaries across all 47 applications.
EOF

cat << 'EOF' > ~/discovery_piscine/agent1/ex00/README.md
# Exercise 00: Two Layers, One AI

## System Prompt Observations

**Test A (Everything in one message):**
Prompt:
> You are an HR recruiter. Summarize this candidate:
> Name: Alice Martin. 5 years in marketing.
> Skills: SEO, copywriting, project management.

Result:
> "Hello! Here is a summary for Alice Martin: Alice Martin is a seasoned marketing professional with 5 years of hands-on experience in the field. She brings strong expertise in SEO, copywriting, and project management, making her a well-rounded candidate for marketing roles. Let me know if you need any further details!"

**Test B (System prompt + User message):**
System Prompt:
> You are an HR recruiter at a tech company that uses ATS software.
> You write concise, structured candidate summaries.
> Respond in plain text, 3 sentences maximum.
> Never add greetings, opinions, or extra commentary.

User Message:
> Name: Alice Martin. 5 years in marketing.
> Skills: SEO, copywriting, project management.
> Write a summary.

Result:
> "Alice Martin has five years of experience in marketing. Her core competencies include SEO, copywriting, and project management. She presents a solid background for structured marketing operations."
EOF
