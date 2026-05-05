
# ============================================================
#         AI CONTENT GENERATOR TOOL
#         A beginner-friendly Python CLI project
# ============================================================
# What this program does:
#   - Generates Instagram captions with emojis & hashtags
#   - Generates 3 engaging YouTube titles
#   - Generates a professional LinkedIn post
#   - Runs in a loop until the user chooses to exit
# No paid APIs needed — uses built-in Python logic!
# ============================================================

import random  # We'll use random to pick from lists of templates
import sys
import io

# Fix for Windows terminals that don't support Unicode/emojis by default
# This forces the output stream to use UTF-8 encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')


# ──────────────────────────────────────────────
# 📸 FUNCTION 1: Instagram Caption Generator
# ──────────────────────────────────────────────
def generate_instagram_caption(topic):
    """
    Generates a catchy Instagram caption based on the given topic.
    Includes emojis and relevant hashtags.
    """

    # List of caption templates — {topic} will be replaced with the user's input
    caption_templates = [
        "✨ Embracing every moment of {topic} like never before! 🌟 Life is short — make it count. 💫",
        "🔥 {topic} is not just a passion, it's a lifestyle! Keep grinding, keep shining. 💪🌈",
        "🌿 Found my happy place in the world of {topic}. 🥰 What's yours? Drop it below! 👇",
        "💡 They said it was impossible — then I discovered {topic}. 😎 Dream big, act bigger!",
        "🎯 Every expert was once a beginner. My journey with {topic} starts today! 🚀✨",
        "🌸 {topic} vibes only! ✨ Because life is too short for anything less than amazing. 💖",
        "🎉 Celebrating my love for {topic} one day at a time! Who else relates? 🙌🔥",
        "💥 {topic} changed my perspective on everything. This is just the beginning! 🌍💫",
    ]

    # List of hashtag sets related to different moods/styles
    hashtag_sets = [
        "#Inspiration #Motivation #{topic} #DailyVibes #Positivity #GoodVibes #LifeGoals",
        "#Trending #{topic} #ContentCreator #ViralPost #ExplorePage #Aesthetic #Lifestyle",
        "#Passion #{topic} #HustleHard #NeverGiveUp #DreamBig #Growth #Success",
        "#LoveThis #{topic} #InstaDaily #MoodOfTheDay #FeelGood #HappyVibes #Grateful",
        "#Creative #{topic} #ArtOfLife #BeYourself #Mindset #Winning #Blessed",
    ]

    # Randomly pick one caption template and one hashtag set
    caption = random.choice(caption_templates).replace("{topic}", topic.title())
    hashtags = random.choice(hashtag_sets).replace("{topic}", topic.replace(" ", ""))

    # Combine caption + hashtags and return
    full_caption = f"\n{caption}\n\n{hashtags}\n"
    return full_caption


# ──────────────────────────────────────────────
# 🎬 FUNCTION 2: YouTube Title Generator
# ──────────────────────────────────────────────
def generate_youtube_titles(topic):
    """
    Generates 3 engaging YouTube title ideas based on the given topic.
    Uses proven YouTube title formulas (curiosity, how-to, numbers, etc.)
    """

    # Pool of YouTube title formulas — {topic} gets replaced
    title_pool = [
        # How-To / Tutorial style
        f"How to Master {topic.title()} in Just 7 Days (Complete Beginner's Guide)",
        f"I Tried {topic.title()} for 30 Days — Here's What Happened 😱",
        f"The ONLY {topic.title()} Guide You'll Ever Need in 2025",

        # Curiosity / Clickbait style
        f"Nobody Talks About THIS When It Comes to {topic.title()}...",
        f"The Dark Truth About {topic.title()} That No One Tells You",
        f"Why 90% of People FAIL at {topic.title()} (And How to Fix It)",

        # Listicle style
        f"10 SHOCKING Facts About {topic.title()} You Didn't Know",
        f"5 {topic.title()} Tips That Will Change Your Life Forever 🔥",
        f"Top 7 Mistakes Beginners Make with {topic.title()} (And How to Avoid Them)",

        # Story / Vlog style
        f"My {topic.title()} Journey: From Zero to Hero in 60 Days",
        f"I Became a {topic.title()} Expert in 1 Week — Here's My Secret",
        f"We Tested EVERY {topic.title()} Method — Only ONE Actually Works",

        # Challenge / Experiment style
        f"{topic.title()} Challenge: Can You Do THIS in 24 Hours? 🤯",
        f"Extreme {topic.title()} Experiment — Results Were Unbelievable!",
        f"What Happens When You Do {topic.title()} Every Day for a Month?",
    ]

    # Randomly pick 3 unique titles from the pool
    selected_titles = random.sample(title_pool, 3)
    return selected_titles


# ──────────────────────────────────────────────
# FUNCTION 3: LinkedIn Post Generator
# ──────────────────────────────────────────────
def generate_linkedin_post(topic):
    """
    Generates a professional, human-sounding LinkedIn post.
    Structure: Hook → Story/Insight → Lesson → CTA/Question
    Uses simple, friendly language — not robotic or repetitive.
    Max 2 emojis, max 3 hashtags.
    """

    t = topic.title()   # Capitalize the topic nicely (e.g. "learning coding" → "Learning Coding")
    tl = topic.lower()  # Lowercase version for natural mid-sentence use

    # ── PART 1: HOOKS — first line must grab attention immediately ──
    # Written like a real person opening a conversation, not a headline
    hooks = [
        f"Six months ago, I knew almost nothing about {tl}.",
        f"Nobody told me that {tl} would change how I think about work.",
        f"I used to avoid {tl}. Now it's the thing I look forward to most.",
        f"Here's something I wish someone had told me earlier about {tl}:",
        f"The moment I took {tl} seriously, everything started to shift.",
        f"I made a lot of mistakes when I started with {tl}. That's the honest truth.",
        f"Most people overcomplicate {tl}. I did too, for a long time.",
        f"One small decision to explore {tl} turned into something I didn't expect.",
    ]

    # ── PART 2: STORY / INSIGHT — 2–3 lines of real, relatable context ──
    # Sounds like someone sharing an actual experience, not a motivational quote
    stories = [
        f"I started small — just 20 minutes a day. No big plan, no pressure.\n"
        f"But slowly, I started noticing real progress. The kind you can actually measure.\n"
        f"It wasn't about being perfect. It was about being consistent.",

        f"At first, it felt overwhelming. There was so much to learn and I didn't know where to begin.\n"
        f"I kept it simple: one concept at a time, one day at a time.\n"
        f"That approach made all the difference.",

        f"I remember sitting down one afternoon, completely stuck and frustrated.\n"
        f"I almost gave up. But I gave it one more try — and something clicked.\n"
        f"That moment reminded me why I started in the first place.",

        f"What helped me most wasn't a course or a book.\n"
        f"It was showing up regularly, even on days when I didn't feel like it.\n"
        f"Discipline, not motivation, is what actually moves you forward.",

        f"I didn't have a mentor or a roadmap. I just started doing the work.\n"
        f"Some days were great. Some days, I felt like I was going in circles.\n"
        f"But each day added up — and that's the part people don't talk about enough.",

        f"The biggest lesson? You don't need to feel ready to start.\n"
        f"I wasn't ready either. But taking that first step was the most important thing I ever did.\n"
        f"Everything else followed from there.",
    ]

    # ── PART 3: VALUE / LESSON — one clear takeaway from the experience ──
    # Practical, honest, not preachy
    lessons = [
        f"If you're exploring {tl} right now: keep going. Progress is rarely linear, but it is real.",
        f"The skills you build through {tl} extend well beyond the topic itself — they shape how you approach every challenge.",
        f"Don't wait for the perfect time to dive into {tl}. The right time is whenever you start.",
        f"Working on {tl} taught me patience. And honestly, that skill has helped me more than anything else.",
        f"What I learned from {tl} is that growth feels slow — until suddenly, it doesn't.",
        f"If {tl} feels hard right now, that's actually a good sign. Hard things are worth doing.",
    ]

    # ── PART 4: CALL TO ACTION — ends the post with a genuine question ──
    # Invites real conversation, not a generic "follow me" ask
    ctas = [
        f"What's one thing you've learned from working on {tl} that you didn't expect? I'd love to hear.",
        f"Are you currently exploring {tl}? What's been the hardest part so far?",
        f"If you're on a similar journey with {tl}, drop a comment — let's connect.",
        f"What advice would you give someone just starting out with {tl}?",
        f"Has {tl} changed how you work or think? I'm curious to know your experience.",
        f"What's the one resource you wish you had when you started learning {tl}?",
    ]

    # ── HASHTAGS — only 3, relevant and clean (no spam) ──
    hashtag_options = [
        f"#{t.replace(' ', '')} #ProfessionalGrowth #LinkedInCommunity",
        f"#{t.replace(' ', '')} #CareerDevelopment #Learning",
        f"#{t.replace(' ', '')} #Growth #WorkLife",
        f"#{t.replace(' ', '')} #PersonalDevelopment #Skills",
    ]

    # ── EMOJI PAIRS — one used in the post, kept minimal ──
    emoji_pairs = ["💡", "🙌", "✅", "🔑", "📌"]

    # Randomly pick one part from each section
    hook    = random.choice(hooks)
    story   = random.choice(stories)
    lesson  = random.choice(lessons)
    cta     = random.choice(ctas)
    tags    = random.choice(hashtag_options)
    emoji   = random.choice(emoji_pairs)

    # ── ASSEMBLE THE FULL POST ──
    # Each part is on its own paragraph for clean readability
    post = (
        f"{hook}\n\n"
        f"{story}\n\n"
        f"{emoji} {lesson}\n\n"
        f"{cta}\n\n"
        f"{tags}"
    )

    return post


# ──────────────────────────────────────────────
# 🖨️ Helper: Print a Stylish Banner
# ──────────────────────────────────────────────
def print_banner():
    """Prints the welcome banner when the program starts."""
    print("\n" + "=" * 55)
    print("   [*]  AI CONTENT GENERATOR TOOL  [*]")
    print("   Your free, smart content assistant!")
    print("=" * 55)


# ──────────────────────────────────────────────
# 📋 Helper: Display the Main Menu
# ──────────────────────────────────────────────
def show_menu():
    """Displays the main menu options to the user."""
    print("\n+------------------------------------+")
    print("|           MAIN MENU                |")
    print("+------------------------------------+")
    print("|  [1]  Instagram Caption Generator  |")
    print("|  [2]  YouTube Title Generator      |")
    print("|  [3]  LinkedIn Post Generator      |")
    print("|  [4]  Exit                         |")
    print("+------------------------------------+")


# ──────────────────────────────────────────────
# 🚀 MAIN PROGRAM — Entry Point
# ──────────────────────────────────────────────
def main():
    """
    Main function that runs the program in a loop.
    Keeps showing the menu until the user chooses to exit.
    """

    # Show the welcome banner once when the program starts
    print_banner()

    # ── MAIN LOOP — keeps running until user selects Exit ──
    while True:

        # Show menu options
        show_menu()

        # Ask the user to pick an option
        choice = input("\n>> Enter your choice (1/2/3/4): ").strip()

        # ── OPTION 1: Instagram Caption ──
        if choice == "1":
            print("\n[Instagram Caption Generator selected!]")
            topic = input("Enter a topic (e.g. travel, fitness, food): ").strip()

            # Make sure the user didn't enter an empty topic
            if not topic:
                print("[!] Topic cannot be empty! Please try again.")
                continue  # Go back to the top of the loop

            print("\n[Generating your Instagram caption...]\n")
            print("-" * 50)
            print("YOUR INSTAGRAM CAPTION:")
            print("-" * 50)
            caption = generate_instagram_caption(topic)
            print(caption)
            print("-" * 50)

        # ── OPTION 2: YouTube Titles ──
        elif choice == "2":
            print("\n[YouTube Title Generator selected!]")
            topic = input("Enter a topic (e.g. Python, cooking, gaming): ").strip()

            # Make sure the user didn't enter an empty topic
            if not topic:
                print("[!] Topic cannot be empty! Please try again.")
                continue  # Go back to the top of the loop

            print("\n[Generating your YouTube titles...]\n")
            print("-" * 60)
            print("YOUR YOUTUBE TITLE IDEAS:")
            print("-" * 60)
            titles = generate_youtube_titles(topic)

            # Print each title with a number
            for i, title in enumerate(titles, start=1):
                print(f"  {i}. {title}")

            print("-" * 60)

        # ── OPTION 3: LinkedIn Post ──
        elif choice == "3":
            print("\n[LinkedIn Post Generator selected!]")
            topic = input("Enter a topic (e.g. learning coding, leadership, remote work): ").strip()

            # Make sure the user didn't enter an empty topic
            if not topic:
                print("[!] Topic cannot be empty! Please try again.")
                continue  # Go back to the top of the loop

            print("\n[Generating your LinkedIn post...]\n")
            print("-" * 60)
            print("YOUR LINKEDIN POST:")
            print("-" * 60)
            post = generate_linkedin_post(topic)
            print()
            print(post)
            print()
            print("-" * 60)

        # ── OPTION 4: Exit ──
        elif choice == "4":
            print("\nThank you for using AI Content Generator Tool!")
            print("Keep creating amazing content!\n")
            break  # Exit the loop and end the program

        # ── Invalid Input Handling ──
        else:
            print(f"\n[!] '{choice}' is not a valid option.")
            print("    Please enter 1, 2, 3, or 4 only.")


# ──────────────────────────────────────────────
# ▶️ Run the program
# ──────────────────────────────────────────────
# This ensures main() only runs when this file
# is executed directly (not when imported elsewhere)
if __name__ == "__main__":
    main()
