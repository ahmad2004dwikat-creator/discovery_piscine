Unlike `USER_PROMPT` in `article.py` which hardcoded a single fixed story, `USER_PROMPT_TEMPLATE` uses a Python `{candidate_profile}` placeholder that gets dynamically populated with each applicant's data at runtime. This separation allows a single script and prompt pair to process dozens of candidates sequentially while keeping the output structure identical for every card.

