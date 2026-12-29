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

Result displayed in index.html: Generated title and 3-sentence analytical introduction covering the Amman 48-hour hackathon offline bilingual AI assistant for neighborhood shops.

What surprised me: I was surprised by how cleanly the Python script separated the AI's persistent identity from the specific request and automatically injected the raw output into a formatted HTML webpage. Unlike the browser chat where formatting often includes extra conversational filler, calling the API through code required explicit plain-text formatting rules so the HTML layout rendered cleanly.

Difference between SYSTEM_PROMPT and USER_PROMPT: SYSTEM_PROMPT establishes the AI's permanent role, persona, and behavioral boundaries before any conversation begins, whereas USER_PROMPT provides the specific task and event details for that single request.

## Full Article Prompt
Serious version prompt: Write a complete journalistic article about this event (Amman 48-hour hackathon students building an offline bilingual AI inventory assistant tested by three local grocery owners). Include a punchy title, a 2-3 sentence hook introduction, 3-4 short body paragraphs, and a natural closing quote from someone involved. Tone: serious, matching the journalist persona.

Satirical version prompt: Rewrite the exact same event as dry, deadpan satire while keeping all the same facts intact. Include a satirical title, a 2-3 sentence introduction in a dry ironic register, 3-4 short body paragraphs with subtle absurdist detachment, and a closing quote framed with dry irony.

What changed between the two: All core facts remained identical (Amman, 48-hour hackathon, offline AI on budget laptops, three grocery owners, Arabic and English support), while the framing instructions shifted from earnest investigative reporting to dry, deadpan irony and absurdist detachment.

3 tips for a colleague:
1. Separate identity from task: Keep your journalist persona and formatting constraints inside SYSTEM_PROMPT, and put only the specific story facts and structural requirements in USER_PROMPT.
2. Enforce plain-text formatting rules when injecting into HTML: Explicitly instruct the model not to use Markdown characters like # or ** so raw symbols do not leak into your webpage paragraphs.
3. Anchor tone shifts with negative constraints: When switching to satire or another style, explicitly command the model not to alter or invent facts so the piece stays grounded in the original story.

