### Which candidate broke the format
Candidate 3 (`Name: unknown`, `Current role: unknown`, `Experience: unknown`, `Skills: unknown`) represents an incomplete edge-case submission. Without explicit missing-data rules, an LLM tends to either fabricate filler skills or break out of the structured card format with conversational disclaimers.

### How I handled the incomplete profile
I added a strict fallback instruction inside both `SYSTEM_PROMPT_LABELED` and `SYSTEM_PROMPT_PROSE` prohibiting any invented details and defining exact fallback phrasing ("Not provided" and an automatic `PASS` recommendation for insufficient data) so Candidate 3 renders cleanly alongside Candidates 1 and 2.

### How I adapted the system prompt for the prose version
To comply with the legal update banning labeled field names (`CANDIDATE`, `SKILLS`, `VERDICT`) and bullet lists, `SYSTEM_PROMPT_PROSE` enforces a 3-sentence plain prose paragraph containing the exact same underlying facts: role and background, top three skills, and a clear shortlist or pass verdict.
