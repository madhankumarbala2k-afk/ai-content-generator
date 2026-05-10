"""
generator.py — AI Content Generator Pro
Core engine: all generation logic lives here.
Both app.py and main.py import from this file.
No external APIs — uses smart template mixing for varied, human-like output.
"""

import random

# ─────────────────────────────────────────────────────────────
# NICHE DATA — adds context-specific flavor to every output
# ─────────────────────────────────────────────────────────────

NICHE_TERMS = {
    "Fitness":    ["discipline", "consistency", "strength", "endurance", "performance"],
    "Business":   ["strategy", "leadership", "ROI", "impact", "growth"],
    "Technology": ["innovation", "automation", "efficiency", "AI", "digital transformation"],
    "Education":  ["knowledge", "skill-building", "mastery", "learning", "growth mindset"],
    "Motivation": ["resilience", "potential", "momentum", "mindset", "breakthrough"],
}

NICHE_INSTA_TAGS = {
    "Fitness":    ["#FitnessLife", "#GymMotivation", "#HealthyHabits"],
    "Business":   ["#Entrepreneurship", "#BusinessGrowth", "#Leadership"],
    "Technology": ["#TechInnovation", "#DigitalAge", "#FutureOfWork"],
    "Education":  ["#LifelongLearning", "#GrowthMindset", "#Education"],
    "Motivation": ["#Motivation", "#MindsetShift", "#PersonalGrowth"],
}

NICHE_LINKEDIN_TAGS = {
    "Fitness":    ["#Wellness", "#Leadership", "#GrowthMindset"],
    "Business":   ["#Business", "#CareerGrowth", "#Leadership"],
    "Technology": ["#Technology", "#Innovation", "#CareerDevelopment"],
    "Education":  ["#Learning", "#Education", "#ProfessionalGrowth"],
    "Motivation": ["#PersonalDevelopment", "#Motivation", "#Success"],
}

NICHE_YT_SUFFIX = {
    "Fitness":    " | Fitness & Wellness",
    "Business":   " | Business Growth Guide",
    "Technology": " | Tech Deep Dive",
    "Education":  " | Complete Learning Guide",
    "Motivation": " | Mindset & Success",
}

# ─────────────────────────────────────────────────────────────
# INSTAGRAM — Template Pools by Tone
# ─────────────────────────────────────────────────────────────

INSTA_HOOKS = {
    "Professional": [
        "Excellence in {T} is built through deliberate, consistent action.",
        "The standard you set for {T} today defines your results tomorrow.",
        "What separates good from exceptional in {T}? Relentless focus.",
        "Building mastery in {T} is the most valuable investment you can make.",
        "Your work in {T} speaks before you ever enter a room.",
    ],
    "Casual": [
        "Okay so {T} just completely changed my life and I'm not even joking 😭",
        "Can we talk about how underrated {T} actually is? Like genuinely.",
        "Not me being obsessed with {T} again... it's giving everything ✨",
        "POV: You discover {T} and now you can't imagine life before it.",
        "The way {T} has been living rent-free in my head lately 😩✨",
    ],
    "Funny": [
        "My relationship with {T}: it's complicated. 😂",
        "Me before {T}: lost. Me after: still lost but confidently. 💀",
        "I told myself 5 minutes on {T}. That was 4 hours ago. Send help. 😭",
        "Nobody asked, but here's why {T} is running my entire life rn. 🤡",
        "If loving {T} is wrong, I don't want to be right. 😅",
    ],
    "Motivational": [
        "Every day you invest in {T} is a day you invest in your future self. 🔥",
        "The discomfort you feel with {T} right now? That's called growth. 💪",
        "Your future self will look back at your {T} journey and smile. ✨",
        "The only bad {T} session is the one you decided to skip. 🚀",
        "You are one {T} decision away from a completely different life. 💥",
    ],
    "Storytelling": [
        "I didn't plan on {T} becoming this important to me. And yet, here we are.",
        "Six months ago, I had no idea how much {T} would change everything.",
        "There was a moment when {T} stopped being something I did — and became who I am.",
        "I almost gave up on {T} entirely. Here's what stopped me.",
        "The day I started taking {T} seriously was the day everything shifted.",
    ],
}

INSTA_BODY_MEDIUM = {
    "Professional": [
        "In the world of {N}, those who commit to {T} don't just improve — they lead.",
        "The professionals excelling at {T} share one thing: they never stop refining.",
        "Every hour invested in {T} compounds. Results show up when you least expect them.",
        "Treating {T} as a long-term strategy, not a quick win, changes everything.",
    ],
    "Casual": [
        "Honestly if you're not into {T} yet, what are you even doing? 😭",
        "My whole feed has become {T} content and I have zero regrets about it.",
        "Tell me you love {T} without telling me — I'll wait. 😏",
        "Started as a vibe, now it's my whole personality. No apologies. ✨",
    ],
    "Funny": [
        "My therapist said I need balance. I told her {T} IS my balance. 😂",
        "At this point {T} is basically a personality trait and I'm fully leaning in.",
        "I've accepted that {T} will be the main character in my life story. Moving on. 💀",
        "There are two kinds of people: those who get {T}, and those who will.",
    ],
    "Motivational": [
        "The {N} world rewards those who show up, even on hard days.",
        "Don't wait to feel ready. Start with {T}, and motivation follows.",
        "Success in {T} isn't a secret — it's just consistency everyone ignores.",
        "Small steps in {T} every day create massive change over time.",
    ],
    "Storytelling": [
        "It started as something small — just me, curious about {T}, with no plan.",
        "The journey wasn't linear. Some weeks I thrived. Others, I barely survived.",
        "What I didn't tell anyone: I almost quit {T} three times before finding my rhythm.",
        "Looking back, every struggle with {T} was a chapter I needed to reach the good part.",
    ],
}

INSTA_BODY_LONG = {
    "Professional": [
        "The market rewards depth, not breadth. Going deep into {T} separates you from noise.",
        "The professionals who win at {T} treat setbacks as data, not failure.",
    ],
    "Casual": [
        "Like I genuinely talk about {T} so much my friends are probably tired of it. 😅",
        "It's gone from hobby to obsession to lifestyle and I wouldn't change a thing. ✨",
    ],
    "Funny": [
        "My search history is 90% {T} content and I have no plans to change that. 💀",
        "What started as curiosity became a complete lifestyle overhaul. Worth it. Probably.",
    ],
    "Motivational": [
        "Every master was once a beginner who simply refused to give up. You're in your story.",
        "The gap between where you are and where you want to be closes one day at a time.",
    ],
    "Storytelling": [
        "Nobody prepared me for how much {T} would test my patience, confidence, and grit.",
        "The hardest part wasn't the learning — it was trusting the process when I saw no results.",
    ],
}

INSTA_CLOSINGS = {
    "Professional": [
        "The results speak for themselves. Are you building yours?",
        "Excellence is a daily choice. Make it.",
        "Drop a 🔥 if {T} is part of your 2025 growth plan.",
    ],
    "Casual": [
        "Who else feels this? Drop a 🙋 below!",
        "Tag someone who needs to discover {T} right now! 👇",
        "Save this if you needed the reminder. You're welcome. 💕",
    ],
    "Funny": [
        "You're welcome. Or sorry. Still deciding. 😂",
        "Comment 'same' if this is literally your life too. 😭",
        "Don't @ me unless you agree. 😤✨",
    ],
    "Motivational": [
        "Drop a 💪 if you're committed to showing up today.",
        "Comment 'I'm in' and let's hold each other accountable. 🔥",
        "Save this for the days you need a reminder. You've got this.",
    ],
    "Storytelling": [
        "Has {T} changed your life too? Tell me in the comments. 👇",
        "What chapter are you on with {T}? Share it below.",
        "I'd love to hear your story. Drop it in the comments.",
    ],
}


def generate_instagram_captions(topic, tone, length, niche, count=3):
    """
    Generate 'count' Instagram captions.
    Varies hook, body, closing, and hashtags for each output.
    """
    T = topic.title()
    N = random.choice(NICHE_TERMS[niche])
    niche_tags = " ".join(NICHE_INSTA_TAGS[niche])
    general_tags = [
        f"#Inspiration #{T.replace(' ', '')} #Lifestyle",
        f"#ContentCreator #{T.replace(' ', '')} #DailyMotivation",
        f"#Growth #{T.replace(' ', '')} #LifeGoals",
        f"#ViralPost #{T.replace(' ', '')} #Success",
    ]

    hooks_pool    = INSTA_HOOKS[tone].copy()
    body_m_pool   = INSTA_BODY_MEDIUM[tone].copy()
    body_l_pool   = INSTA_BODY_LONG[tone].copy()
    closing_pool  = INSTA_CLOSINGS[tone].copy()

    results = []
    random.shuffle(hooks_pool)
    random.shuffle(closing_pool)

    for i in range(count):
        hook    = hooks_pool[i % len(hooks_pool)].replace("{T}", T).replace("{N}", N)
        closing = closing_pool[i % len(closing_pool)].replace("{T}", T)

        if length == "Short":
            body_text = ""
        elif length == "Medium":
            body = random.choice(body_m_pool).replace("{T}", T).replace("{N}", N)
            body_text = f"\n{body}\n"
        else:  # Long
            b1 = random.choice(body_m_pool).replace("{T}", T).replace("{N}", N)
            b2 = random.choice(body_l_pool).replace("{T}", T).replace("{N}", N)
            body_text = f"\n{b1}\n{b2}\n"

        tags = f"{niche_tags} {random.choice(general_tags)}"
        caption = f"{hook}{body_text}\n{closing}\n\n{tags}"
        results.append(caption)

    return results


# ─────────────────────────────────────────────────────────────
# YOUTUBE TITLE — Template Pools by Tone
# ─────────────────────────────────────────────────────────────

YOUTUBE_TITLES = {
    "Professional": [
        "The Complete {T} Masterclass: Strategy, Systems & Results (2025)",
        "How to Build a {T} Framework That Actually Delivers Results",
        "{T} Explained: What Every Professional Needs to Know",
        "The Evidence-Based Approach to {T} | Expert Breakdown",
        "Why Your {T} Strategy Isn't Working (And How to Fix It Fast)",
        "Mastering {T}: A Step-by-Step Professional Guide",
        "{T} Best Practices: What High Performers Do Differently",
        "The {T} Playbook: From Beginner to Expert in Record Time",
    ],
    "Casual": [
        "I tried {T} for 30 days... honest results only 😅",
        "everything you need to know about {T} (no cap) 🔥",
        "How I got into {T} with zero experience (full honest story)",
        "let's talk about {T}... nobody is being real about this",
        "I spent way too long figuring out {T} so you don't have to 😭",
        "The {T} video I wish existed when I was starting out",
        "Real talk: is {T} actually worth it? My honest take",
        "how {T} quietly changed my entire life (storytime)",
    ],
    "Funny": [
        "I Tried {T} With Absolutely No Idea What I Was Doing",
        "{T}: A Comedy of Errors (My Brutally Honest Journey) 😂",
        "Why I'm Terrible at {T} But Won't Stop Talking About It",
        "I Broke Every Rule of {T} — Here's What Happened",
        "{T} Made Me Look Ridiculous: Here's the Proof 💀",
        "What Nobody Tells You About {T} (Spoiler: It's Chaos)",
        "Attempting {T} as a Complete Beginner Was a Huge Mistake",
        "I Spent $0 on {T} and Learned Everything the Hard Way",
    ],
    "Motivational": [
        "How {T} Will Change Your Life If You Actually Commit 🔥",
        "The {T} Mindset Shift That Transforms Everything",
        "Stop Overthinking {T} — Do This Instead 💪",
        "Why Starting {T} Today Is the Best Decision You'll Make",
        "The One {T} Habit That Separates Winners From Everyone Else",
        "From Zero to {T} in 90 Days: The Mindset That Made It Possible",
        "What {T} Taught Me About Discipline, Consistency, and Success",
        "{T} Saved My Career (And Here's How It Can Help You Too)",
    ],
    "Storytelling": [
        "The Day {T} Completely Changed How I See Everything",
        "My Honest {T} Journey: The Good, the Bad, and the Ugly",
        "I Almost Quit {T} Three Times — Here's What Kept Me Going",
        "How I Discovered {T} at My Lowest Point (And What Happened Next)",
        "The {T} Moment That Made Me Start Over From Scratch",
        "My First Year With {T}: Everything Nobody Prepared Me For",
        "The Unexpected Way {T} Opened Every Door I Needed",
        "{T} Broke Me — Then Built Me Back Better",
    ],
}


def generate_youtube_titles(topic, tone, length, niche, count=3):
    """
    Generate 'count' YouTube titles.
    Short = punchy (trimmed), Medium = standard, Long = adds niche context.
    """
    T = topic.title()
    pool = [t.replace("{T}", T) for t in YOUTUBE_TITLES[tone]]
    random.shuffle(pool)
    selected = pool[:count]

    results = []
    for title in selected:
        if length == "Short":
            # Keep it punchy — strip after colons or parentheses
            for sep in [" | ", " (", ": "]:
                if sep in title:
                    title = title.split(sep)[0].strip()
                    break
            if len(title) > 60:
                title = title[:57] + "..."
        elif length == "Long":
            # Add niche suffix for extra context
            if len(title) < 70:
                title = title + NICHE_YT_SUFFIX[niche]
        results.append(title)

    return results


# ─────────────────────────────────────────────────────────────
# LINKEDIN POST — Template Pools by Tone
# ─────────────────────────────────────────────────────────────

LINKEDIN_HOOKS = {
    "Professional": [
        "Most people approach {T} the wrong way. Here's what actually works:",
        "After seeing this firsthand, I can tell you: {T} makes or breaks careers.",
        "The professionals who thrive with {T} share one underrated habit.",
        "I've reviewed dozens of {T} strategies. The best ones have this in common:",
        "{T} is not a soft skill. It's a competitive advantage — and most people overlook it.",
    ],
    "Casual": [
        "Can I be honest about something most people won't say about {T}?",
        "Nobody told me this when I started with {T}. I'm telling you now.",
        "I used to think {T} wasn't for me. I was completely, embarrassingly wrong.",
        "Real talk: {T} changed how I work, and I almost missed it entirely.",
        "Here's the {T} advice I wish someone gave me three years ago:",
    ],
    "Funny": [
        "My {T} journey started as a quiet disaster. It remains... eventful. 😄",
        "I once gave confident advice on {T}. I was spectacularly wrong. Here's the lesson:",
        "Fair warning: this {T} post contains humbling lessons and mild embarrassment.",
        "What they show you about {T}: polished highlights. What actually happens: this story.",
    ],
    "Motivational": [
        "Six months ago, I was completely stuck. {T} was the thing that changed everything.",
        "The best time to start with {T} was yesterday. The second best time is right now.",
        "Nobody is born knowing {T}. Every expert you admire started exactly where you are.",
        "I've seen people transform their careers through {T}. It starts with one decision.",
    ],
    "Storytelling": [
        "Three years ago, I knew nothing about {T}. Here's what happened when I finally started:",
        "I almost didn't pursue {T}. One conversation changed that.",
        "The moment that shifted my relationship with {T} happened on an ordinary Tuesday.",
        "I failed at {T}. More than once. This is the story of what came after.",
    ],
}

# Stories are tone-neutral (they're personal narratives that fit any tone)
LINKEDIN_STORIES = [
    (
        "I started without a roadmap — no mentor, no perfect plan, just a decision to begin.\n"
        "Some weeks felt like real progress. Others felt like I was moving backward.\n"
        "But I kept showing up. And slowly, the results started to compound."
    ),
    (
        "The beginning was uncomfortable. I didn't know the right questions, let alone the answers.\n"
        "I made mistakes I'd later recognize as the most valuable part of the whole experience.\n"
        "That discomfort? It was the learning, happening in real time."
    ),
    (
        "I almost quit in the second month. Everything felt harder than expected.\n"
        "What kept me going wasn't motivation — it was the small habit of not stopping.\n"
        "One day at a time turned into one month, then one year."
    ),
    (
        "The people I admired in this space all had one thing in common.\n"
        "They didn't start with a perfect strategy. They started, adjusted, and kept going.\n"
        "That's the part no one highlights in the success stories."
    ),
    (
        "I spent a lot of time waiting for the 'right moment' to start.\n"
        "There was no right moment. There was just the moment I decided to begin anyway.\n"
        "Looking back, that decision was the most important one I made."
    ),
    (
        "What surprised me most wasn't how hard it was — it was how different it looked up close.\n"
        "From the outside, it seemed intimidating. From the inside, it was just daily decisions.\n"
        "Small ones, made consistently, that added up to something real."
    ),
]

LINKEDIN_LESSONS = {
    "Professional": [
        "If you're working on {T} right now: stay the course. Results are built in the quiet moments.",
        "The skills you develop through {T} extend far beyond the topic — they shape how you lead.",
        "Professionals who invest in {T} don't just keep up. They get ahead.",
        "In a competitive landscape, depth in {T} is the differentiator nobody talks about enough.",
    ],
    "Casual": [
        "If you're exploring {T} right now: keep going. Progress is rarely linear, but it is real.",
        "Don't wait for the perfect time to dive into {T}. The right time is whenever you start.",
        "What I learned from {T} is that growth feels slow — until suddenly, it doesn't.",
        "If {T} feels hard right now, that's actually a good sign. Hard things are worth doing.",
    ],
    "Funny": [
        "Turns out {T} doesn't care about your excuses. Neither does progress. Funny how that works.",
        "I learned more from failing at {T} than from any course I paid for. Wild, right?",
        "The {T} learning curve is steep. The view from the top is worth the bruises.",
    ],
    "Motivational": [
        "Your future self is counting on the version of you that chooses {T} today.",
        "Every expert in {T} was once exactly where you are — overwhelmed and unsure. They started anyway.",
        "The gap between where you are and where you want to be with {T} closes one day at a time.",
        "You already have everything you need to start with {T}. The rest comes from doing.",
    ],
    "Storytelling": [
        "Looking back, {T} taught me more about patience and perseverance than anything else.",
        "The story of my growth with {T} isn't about talent. It's about showing up when it was hard.",
        "I didn't just learn {T}. I learned what I was made of while learning it.",
    ],
}

LINKEDIN_CTAS = [
    "What's one thing you've learned from {T} that you didn't expect? I'd love to hear it.",
    "Are you currently working on {T}? What's been the hardest part so far?",
    "If you're on a similar journey with {T}, drop a comment — let's connect.",
    "What advice would you give someone just starting out with {T}?",
    "Has {T} changed how you work or think? I'm genuinely curious about your experience.",
    "What's the one resource you wish you had when you started learning {T}?",
    "What would you tell your past self before starting {T}? Drop it below.",
]


def generate_linkedin_posts(topic, tone, length, niche, count=2):
    """
    Generate 'count' LinkedIn posts.
    Each post has: Hook → Story → Lesson → CTA → Hashtags.
    Length controls how much story content is included.
    """
    T = topic.title()
    tl = topic.lower()
    tags = " ".join(NICHE_LINKEDIN_TAGS[niche])

    hook_pool   = LINKEDIN_HOOKS[tone].copy()
    lesson_pool = LINKEDIN_LESSONS[tone].copy()
    cta_pool    = LINKEDIN_CTAS.copy()
    story_pool  = LINKEDIN_STORIES.copy()

    random.shuffle(hook_pool)
    random.shuffle(story_pool)
    random.shuffle(cta_pool)

    # Single emoji used once per post (kept minimal for professionalism)
    emojis = ["💡", "🙌", "✅", "🔑", "📌", "💼"]

    results = []
    for i in range(count):
        hook    = hook_pool[i % len(hook_pool)].replace("{T}", T).replace("{tl}", tl)
        story   = story_pool[i % len(story_pool)]
        lesson  = random.choice(lesson_pool).replace("{T}", T).replace("{tl}", tl)
        cta     = cta_pool[i % len(cta_pool)].replace("{T}", tl)
        emoji   = random.choice(emojis)

        if length == "Short":
            # Hook + lesson + CTA only
            post = f"{hook}\n\n{emoji} {lesson}\n\n{cta}\n\n{tags}"
        elif length == "Medium":
            # Hook + 2 story lines + lesson + CTA
            story_lines = story.split("\n")
            short_story = "\n".join(story_lines[:2])
            post = f"{hook}\n\n{short_story}\n\n{emoji} {lesson}\n\n{cta}\n\n{tags}"
        else:  # Long
            # Full structure
            post = f"{hook}\n\n{story}\n\n{emoji} {lesson}\n\n{cta}\n\n{tags}"

        results.append(post)

    return results


# ─────────────────────────────────────────────────────────────
# MULTI CONTENT GENERATOR
# ─────────────────────────────────────────────────────────────

def generate_all(topic, tone, length, niche):
    """
    Generate all content types at once:
      - 3 Instagram captions
      - 3 YouTube titles
      - 2 LinkedIn posts
    Returns a dictionary with all results.
    """
    return {
        "instagram": generate_instagram_captions(topic, tone, length, niche, count=3),
        "youtube":   generate_youtube_titles(topic, tone, length, niche, count=3),
        "linkedin":  generate_linkedin_posts(topic, tone, length, niche, count=2),
    }


# ─────────────────────────────────────────────────────────────
# FILE SAVE UTILITY
# ─────────────────────────────────────────────────────────────

def format_output_for_file(topic, tone, length, niche, results):
    """
    Format all generated content into a readable .txt string.
    Used for both download and file save features.
    """
    sep = "=" * 60
    lines = [
        sep,
        "  AI CONTENT GENERATOR PRO — Saved Output",
        sep,
        f"  Topic  : {topic.title()}",
        f"  Tone   : {tone}",
        f"  Length : {length}",
        f"  Niche  : {niche}",
        sep, "",
    ]

    if "instagram" in results:
        lines.append("📸 INSTAGRAM CAPTIONS")
        lines.append("-" * 50)
        for i, c in enumerate(results["instagram"], 1):
            lines.append(f"\n[Caption {i}]\n{c}\n")

    if "youtube" in results:
        lines.append("🎬 YOUTUBE TITLES")
        lines.append("-" * 50)
        for i, t in enumerate(results["youtube"], 1):
            lines.append(f"  {i}. {t}")
        lines.append("")

    if "linkedin" in results:
        lines.append("\n💼 LINKEDIN POSTS")
        lines.append("-" * 50)
        for i, p in enumerate(results["linkedin"], 1):
            lines.append(f"\n[Post {i}]\n{p}\n")

    lines.append(sep)
    return "\n".join(lines)


# ─────────────────────────────────────────────────────────────
# VIRAL HOOK GENERATOR
# ─────────────────────────────────────────────────────────────

VIRAL_HOOKS = {
    "curiosity": [
        "Nobody talks about this side of {T} — but it changes everything.",
        "The {T} secret that took me 3 years to figure out (it's simpler than you think).",
        "Why 90% of people get {T} completely wrong — and how to be in the 10%.",
        "I stumbled on a {T} insight that made me rethink everything. Here it is.",
        "The uncomfortable truth about {T} that most people avoid.",
    ],
    "contrarian": [
        "Hot take: {T} is overrated. Here's what actually moves the needle.",
        "Stop doing {T} the traditional way. It's holding you back.",
        "Everyone says {T} is the answer. I disagree — and here's why.",
        "The {T} advice you're getting is outdated. This is what works now.",
        "Unpopular opinion: most {T} 'best practices' are just noise.",
    ],
    "story": [
        "I failed at {T} for 6 months straight. Then one shift changed everything.",
        "The day I almost quit {T} — and why I'm so glad I didn't.",
        "I had zero background in {T}. 12 months later, here's where I am.",
        "My first attempt at {T} was a disaster. My second attempt changed my career.",
        "What nobody told me before I started {T} — and what I'd tell myself now.",
    ],
    "value": [
        "5 {T} principles that took me years to learn (save this):",
        "The {T} framework I use every single day — simple, fast, effective:",
        "If I had to start {T} from scratch, this is exactly what I'd do:",
        "3 {T} moves that 10x'd my results. No fluff, just what actually worked:",
        "The {T} checklist I wish someone gave me on day one:",
    ],
    "pattern_interrupt": [
        "Forget everything you've been told about {T}. Start here instead.",
        "This is not your typical {T} post. Read it anyway.",
        "Warning: this {T} perspective might actually change how you work.",
        "You've seen {T} content before. You haven't seen it from this angle.",
        "This is the {T} conversation people are scared to have publicly.",
    ],
}

HOOK_CATEGORIES = list(VIRAL_HOOKS.keys())


def generate_viral_hooks(topic, count=5):
    """
    Generate 'count' viral hooks across different hook categories.
    Returns list of dicts: {category, hook, score}
    """
    T = topic.title()
    results = []
    cats = HOOK_CATEGORIES.copy()
    random.shuffle(cats)

    for i in range(count):
        cat = cats[i % len(cats)]
        pool = VIRAL_HOOKS[cat].copy()
        hook = random.choice(pool).replace("{T}", T)
        score = random.randint(72, 97)  # simulated engagement score
        results.append({"category": cat.replace("_", " ").title(), "hook": hook, "score": score})

    return results


def engagement_score(content_type, tone, length):
    """Return a simulated engagement score (65–98) based on content settings."""
    base = {"instagram": 82, "youtube": 78, "linkedin": 75, "viral": 90}
    tone_bonus = {"Motivational": 8, "Funny": 6, "Storytelling": 5, "Casual": 3, "Professional": 1}
    len_bonus = {"Short": 4, "Medium": 2, "Long": 0}
    score = base.get(content_type, 75) + tone_bonus.get(tone, 0) + len_bonus.get(length, 0)
    return min(score + random.randint(-3, 3), 98)

