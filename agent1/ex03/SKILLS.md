**Test A result (everything in one message):**
"Hello! Here is a summary for Alice Martin: Alice Martin is a seasoned marketing professional with 5 years of hands-on experience in the field. She brings strong expertise in SEO, copywriting, and project management, making her a well-rounded candidate for marketing roles. Let me know if you need any further details!"

**Test B result (with system prompt):**
"Alice Martin has five years of experience in marketing. Her core competencies include SEO, copywriting, and project management. She presents a solid background for structured marketing operations."

**Why the system prompt approach is more reliable:**
Separating behavioral rules into the system prompt isolates permanent formatting constraints from individual candidate data, preventing conversational filler and random structural variations. Across 47 profiles, this guarantees every summary follows the exact same length and plain-text structure required by ATS software and the hiring committee.

## Chosen Approach
Using a dedicated system prompt establishes a persistent contract that governs tone, length, and formatting before any candidate profile is read. Unlike single-message prompts where the model improvises structure on every run, a system prompt ensures consistent, predictable summaries across all 47 applications.

## Format Tests

**Format A — Labeled fields:**
System prompt used:
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

Result:
PROFILE: Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor in Business Administration.
STRENGTHS: She brings strong conflict resolution skills, proficiency in CRM tools, and fluent English.
WATCH OUT: Her profile lacks specific industry context, team size managed, or measurable support metrics.

**Format B — Bullet list:**
System prompt used:
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

Result:
- Sophie Bernard holds a Bachelor in Business Administration and has 3 years of experience as a customer support manager.
- Her core strengths include conflict resolution, CRM tools, and fluent English.
- She is well-suited for customer-facing leadership roles, though quantitative performance metrics are not listed.

**Format C — One-line verdict:**
System prompt used:
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

Result:
SHORTLIST: Sophie Bernard combines three years of customer support management experience with a Business Administration degree, fluent English, and strong CRM and conflict resolution skills.

**My recommendation to the hiring committee:**
I recommend Format A (Labeled fields) because consistent field names allow Applicant Tracking Systems (ATS) to parse every candidate summary reliably without manual cleanup. At the same time, it gives the hiring committee a fast, standardized breakdown of background, strengths, and potential gaps for all 47 applicants.

## Chosen Format
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

I chose Format A because fixed field labels enforce strict structural consistency for automated ATS parsing while highlighting both candidate strengths and missing information for human reviewers.

## First Card Prompts

**System prompt used in profile.py:**
You are an HR recruiter at a tech company using ATS software. Summarize each candidate using plain text only (no markdown symbols like ** or #) and follow this exact structure:
CANDIDATE: [Full Name] — [Current or Last Role]
SKILLS:
- [Skill 1]
- [Skill 2]
- [Skill 3]
VERDICT: [One-sentence recruiter verdict starting with SHORTLIST or PASS]

Use 3 bullet points maximum under SKILLS. Never add greetings, extra labels, or commentary outside these fields.

**User prompt template used in profile.py:**
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.

**What would happen without the system prompt:**
Without the system prompt, the AI would likely write a free-form paragraph or include conversational introductions and inconsistent bullet counts. Every candidate card in index.html would look structurally different, breaking ATS parsing and visual uniformity across the dashboard.

## Format Robustness

**Which candidate broke my format:**
Candidate 3 (where Name, Current role, Experience, and Skills were all marked "unknown") exposed a failure mode: without explicit fallback rules, the AI either hallucinates placeholder skills or abandons the required field structure to complain about missing data.

**How I handled the incomplete profile:**
I added an explicit negative constraint and fallback rule in both system prompts forbidding the model from inventing missing facts, instructing it to populate missing fields with "Not provided" and issue a clear "PASS" verdict due to insufficient evaluation data while keeping the card structure intact.

**How I adapted for the prose version (plot twist):**
In `SYSTEM_PROMPT_PROSE`, I removed all field labels (`CANDIDATE:`, `SKILLS:`, `VERDICT:`) and bullet points, replacing them with a strict 3-sentence plain prose structure that preserves the exact same information (identity/role, up to 3 skills, and shortlist/pass recommendation) while complying with the legal data-protection requirement.

## Robustness Rules
1. Define explicit fallback behavior for missing data: Always tell the model what exact placeholder text to output when fields are blank or "unknown" so it never hallucinates facts or breaks the template.
2. Pair structural templates with negative formatting constraints: Explicitly forbid greetings, Markdown symbols, or extra commentary outside your schema so automated HTML or ATS parsers receive clean, predictable text.
3. Separate data schema from presentation style: Keep the core information requirements identical when switching between formats (such as labeled fields vs. plain prose) so compliance changes never drop critical evaluation criteria.
