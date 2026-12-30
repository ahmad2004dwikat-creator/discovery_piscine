## System Prompt Observations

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

