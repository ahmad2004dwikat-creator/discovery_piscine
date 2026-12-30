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

