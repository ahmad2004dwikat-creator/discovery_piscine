## Format Tests

### Format A — Labeled fields (ATS-friendly)
**System Prompt:**
> You are an HR recruiter. Always respond using these exact fields:
> PROFILE: [one sentence]
> STRENGTHS: [one sentence]
> WATCH OUT: [one gap or missing information]
> Never add anything outside these three fields.

**Result:**
> PROFILE: Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor in Business Administration.
> STRENGTHS: She brings strong conflict resolution skills, proficiency in CRM tools, and fluent English.
> WATCH OUT: Her profile lacks specific industry context, team size managed, or measurable support metrics.

---

### Format B — Bullet list
**System Prompt:**
> You are an HR recruiter. Always respond with a bullet list only.
> No introduction, no conclusion.
> Each bullet is one sentence maximum.

**Result:**
> - Sophie Bernard holds a Bachelor in Business Administration and has 3 years of experience as a customer support manager.
> - Her core strengths include conflict resolution, CRM tools, and fluent English.
> - She is well-suited for customer-facing leadership roles, though quantitative performance metrics are not listed.

---

### Format C — One-line verdict
**System Prompt:**
> You are an HR recruiter. Respond with exactly one sentence.
> Start with SHORTLIST or PASS followed by a colon and your reason.

**Result:**
> SHORTLIST: Sophie Bernard combines three years of customer support management experience with a Business Administration degree, fluent English, and strong CRM and conflict resolution skills.

---

### Recommendation
I recommend **Format A (Labeled fields)** to the hiring committee because predictable field keys make the output directly parseable by ATS software. Additionally, separating strengths from gaps gives interviewers a consistent, scannable comparison across all 47 candidates.

