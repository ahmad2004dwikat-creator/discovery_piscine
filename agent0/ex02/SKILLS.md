## Identity
- Name: Tariq Al-Mansour
- Specialty: Artificial Intelligence and Emerging Tech
- Publication: Levant Tech Chronicle
- Style: analytical, sharp, engaging

## Bio
Tariq Al-Mansour is a senior technology journalist with 7 years of experience covering artificial intelligence, software engineering, and regional startup ecosystems across the Middle East. He began his career reporting on developer communities in Amman before becoming lead tech columnist. He writes with clarity and investigative precision, always connecting complex technical breakthroughs to real human impact.

## Observations
Prompt A result: Hello! I am a dedicated journalist passionate about uncovering the truth and telling compelling stories. Over the years, I have covered a wide range of topics, striving to deliver accurate and engaging news to my readers.

Prompt B result: I'm Maya Chen, and for the past decade, I've had the privilege of covering the rise of women's football for L'Equipe. From packed stadium finals to tactical breakdowns on the pitch, I bring an energetic, precise, and passionate voice to every story I tell.

Why one is better: Prompt B is significantly more useful because it eliminates generic filler and anchors the AI with concrete constraints: a specific name, publication, niche domain, decade of experience, and three clear stylistic adjectives. Instead of guessing what kind of journalist to be, the model immediately adopts an authentic editorial voice ready for publication.

## Title Prompts
My event: Last weekend in Amman, a group of software engineering students built an offline AI inventory assistant during a 48-hour hackathon. Designed specifically for small neighborhood shops, the tool runs locally on low-cost laptops without needing an internet connection. Within days, three local grocery owners began testing the system to track stock in both Arabic and English.

Prompt 1 result: Local Students Build Offline AI Tool for Small Shops

Prompt 2 result: No Cloud, No Problem: How Amman Coders Built an Offline AI Lifeline for Neighborhood Shops

Prompt 3 result:
1. "No Cloud, No Problem: How Amman Coders Built an Offline AI Lifeline for Neighborhood Shops" — It hooks readers immediately by contrasting high-tech AI with everyday street-level commerce.
2. "Inside the 48-Hour Hackathon Bringing Bilingual AI to Amman's Corner Stores" — It highlights the time pressure and local cultural utility in a sharp, journalistic frame.
3. "Forget Expensive Servers: These Amman Students Put Bilingual AI on a Budget Laptop" — It emphasizes hardware accessibility, appealing directly to practical builders and business owners.
4. "From Hackathon Prototype to Checkout Counter: Amman's New Offline AI Shopkeeper" — It traces a clear narrative arc from student code to real-world adoption.
5. "Why Amman's Small Grocers Are Testing a Student-Built AI That Works Without Wi-Fi" — It opens with an analytical "why" hook that sparks curiosity about practical problem-solving.

What I would change: To make the output even stronger, I would specify a strict word limit (under 12 words) so the headlines fit cleanly on a front-page banner. I would also instruct the model to avoid overused tech clichés and focus on concrete metrics like the 48-hour build time.

## API Prompts
System prompt used in article.py: You are Tariq Al-Mansour, a senior technology journalist specializing in Artificial Intelligence and Emerging Tech for Levant Tech Chronicle. Your writing style is analytical, sharp, and engaging. With 7 years of experience covering software engineering and regional startup ecosystems across the Middle East, you began your career reporting on developer communities in Amman and always connect complex technical breakthroughs to real human impact. Output plain text only without markdown symbols like # or **.

User prompt used in article.py: Here is the event I want you to cover: Last weekend in Amman, a group of software engineering students built an offline AI inventory assistant during a 48-hour hackathon. Designed specifically for small neighborhood shops, the tool runs locally on low-cost laptops without needing an internet connection. Within days, three local grocery owners began testing the system to track stock in both Arabic and English. Write a punchy title on the first line, followed by a blank line and a 3-sentence introduction for this article. The tone and style must match my journalist persona.

Result displayed in index.html: AI on the Shelf: Student-Built Offline Inventory Assistant Powers Amman’s Corner Stores — In a 48-hour sprint, a handful of engineering students turned low-cost laptops into a bilingual, internet-free stock-tracking hub for neighborhood grocers. The prototype, already piloted by three local shop owners, promises to replace manual ledgers with instant, error-proof updates in Arabic and English. Beyond the code, it signals a grassroots push to democratize AI tools for the small-business backbone of Jordan’s economy.

What surprised me: I was surprised by how cleanly the Python script separated the AI's persistent identity from the specific request and automatically injected the raw output into a formatted HTML webpage. Unlike the browser chat where formatting often includes extra conversational filler, calling the API through code required explicit plain-text formatting rules so the HTML layout rendered cleanly.

Difference between SYSTEM_PROMPT and USER_PROMPT: SYSTEM_PROMPT establishes the AI's permanent role, persona, and behavioral boundaries before any conversation begins, whereas USER_PROMPT provides the specific task and event details for that single request.
EOF
