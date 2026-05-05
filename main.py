# ============================================================
#   AI CONTENT GENERATOR PRO — CLI Version (main.py)
#   Run with: python main.py
# ============================================================

import sys
import io
import os
import datetime

# Fix Windows terminal Unicode issues
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

# Import generation functions from core engine
from generator import (
    generate_instagram_captions,
    generate_youtube_titles,
    generate_linkedin_posts,
    generate_all,
    format_output_for_file,
)

# ──────────────────────────────────────────────────────────────
# CONSTANTS — valid options for validation
# ──────────────────────────────────────────────────────────────
TONES   = ["1", "2", "3", "4", "5"]
TONE_MAP = {
    "1": "Professional",
    "2": "Casual",
    "3": "Funny",
    "4": "Motivational",
    "5": "Storytelling",
}
LENGTHS = ["1", "2", "3"]
LENGTH_MAP = {"1": "Short", "2": "Medium", "3": "Long"}

NICHES = ["1", "2", "3", "4", "5"]
NICHE_MAP = {
    "1": "Fitness",
    "2": "Business",
    "3": "Technology",
    "4": "Education",
    "5": "Motivation",
}

# Stores the last generated content (simple session history)
session_history = []


# ──────────────────────────────────────────────────────────────
# UI HELPERS
# ──────────────────────────────────────────────────────────────

def divider(char="=", width=62):
    """Print a divider line."""
    print(char * width)


def header(text):
    """Print a section header."""
    divider()
    print(f"  {text}")
    divider()


def print_banner():
    """Print the welcome banner."""
    print()
    divider("=")
    print("  *** AI CONTENT GENERATOR PRO ***")
    print("  Professional. Varied. Human-like. Free.")
    divider("=")
    print()


def show_main_menu():
    """Display the main menu."""
    print()
    divider("-")
    print("  MAIN MENU")
    divider("-")
    print("  [1]  Instagram Caption Generator")
    print("  [2]  YouTube Title Generator")
    print("  [3]  LinkedIn Post Generator")
    print("  [4]  Multi Generate (All Platforms)")
    print("  [5]  View Session History")
    print("  [6]  Exit")
    divider("-")


def pick_tone():
    """Ask user to select a content tone."""
    print()
    print("  Select TONE:")
    print("  [1] Professional   [2] Casual   [3] Funny")
    print("  [4] Motivational   [5] Storytelling")
    while True:
        choice = input("  >> Tone (1-5): ").strip()
        if choice in TONES:
            return TONE_MAP[choice]
        print("  [!] Please enter a number between 1 and 5.")


def pick_length():
    """Ask user to select output length."""
    print()
    print("  Select LENGTH:")
    print("  [1] Short   [2] Medium   [3] Long")
    while True:
        choice = input("  >> Length (1-3): ").strip()
        if choice in LENGTHS:
            return LENGTH_MAP[choice]
        print("  [!] Please enter 1, 2, or 3.")


def pick_niche():
    """Ask user to select a niche."""
    print()
    print("  Select NICHE:")
    print("  [1] Fitness    [2] Business   [3] Technology")
    print("  [4] Education  [5] Motivation")
    while True:
        choice = input("  >> Niche (1-5): ").strip()
        if choice in NICHES:
            return NICHE_MAP[choice]
        print("  [!] Please enter a number between 1 and 5.")


def get_topic():
    """Ask user for a topic. Loops until a non-empty value is entered."""
    while True:
        topic = input("  >> Topic: ").strip()
        if topic:
            return topic
        print("  [!] Topic cannot be empty. Please try again.")


def ask_save(content, filename_prefix, topic, tone, length, niche, results):
    """Ask if user wants to save output to a .txt file."""
    print()
    save = input("  >> Save output to .txt file? (y/n): ").strip().lower()
    if save == "y":
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename  = f"{filename_prefix}_{topic.replace(' ','_')}_{timestamp}.txt"
        formatted = format_output_for_file(topic, tone, length, niche, results)
        with open(filename, "w", encoding="utf-8") as f:
            f.write(formatted)
        print(f"  [OK] Saved to: {filename}")
    else:
        print("  [OK] Output not saved.")


def add_to_history(content_type, topic, tone):
    """Record an entry in session history."""
    session_history.append({
        "time":  datetime.datetime.now().strftime("%H:%M:%S"),
        "type":  content_type,
        "topic": topic.title(),
        "tone":  tone,
    })


# ──────────────────────────────────────────────────────────────
# DISPLAY HELPERS
# ──────────────────────────────────────────────────────────────

def print_captions(captions):
    """Print Instagram captions to terminal."""
    header("INSTAGRAM CAPTIONS")
    for i, cap in enumerate(captions, 1):
        print(f"\n  [Caption {i}]")
        divider("-", 50)
        print(cap)
        divider("-", 50)


def print_titles(titles):
    """Print YouTube titles to terminal."""
    header("YOUTUBE TITLE IDEAS")
    for i, title in enumerate(titles, 1):
        print(f"  {i}. {title}")
    divider("-", 50)


def print_posts(posts):
    """Print LinkedIn posts to terminal."""
    header("LINKEDIN POSTS")
    for i, post in enumerate(posts, 1):
        print(f"\n  [Post {i}]")
        divider("-", 50)
        print(post)
        divider("-", 50)


# ──────────────────────────────────────────────────────────────
# OPTION HANDLERS
# ──────────────────────────────────────────────────────────────

def handle_instagram():
    """Run the Instagram Caption Generator flow."""
    print()
    header("INSTAGRAM CAPTION GENERATOR")
    print("  Enter a topic to generate 3 unique captions.")
    print()
    print("  Enter TOPIC (e.g. learning Python, gym progress, remote work):")

    topic  = get_topic()
    tone   = pick_tone()
    length = pick_length()
    niche  = pick_niche()

    print("\n  [Generating captions...]\n")
    captions = generate_instagram_captions(topic, tone, length, niche, count=3)
    print_captions(captions)

    add_to_history("Instagram", topic, tone)
    ask_save(captions, "instagram", topic, tone, length, niche, {"instagram": captions})


def handle_youtube():
    """Run the YouTube Title Generator flow."""
    print()
    header("YOUTUBE TITLE GENERATOR")
    print("  Enter a topic to generate 3 engaging title ideas.")
    print()
    print("  Enter TOPIC (e.g. coding tips, fitness journey, AI tools):")

    topic  = get_topic()
    tone   = pick_tone()
    length = pick_length()
    niche  = pick_niche()

    print("\n  [Generating titles...]\n")
    titles = generate_youtube_titles(topic, tone, length, niche, count=3)
    print_titles(titles)

    add_to_history("YouTube", topic, tone)
    ask_save(titles, "youtube_titles", topic, tone, length, niche, {"youtube": titles})


def handle_linkedin():
    """Run the LinkedIn Post Generator flow."""
    print()
    header("LINKEDIN POST GENERATOR")
    print("  Enter a topic to generate 2 professional, human-written posts.")
    print()
    print("  Enter TOPIC (e.g. leadership, learning coding, remote work):")

    topic  = get_topic()
    tone   = pick_tone()
    length = pick_length()
    niche  = pick_niche()

    print("\n  [Generating LinkedIn posts...]\n")
    posts = generate_linkedin_posts(topic, tone, length, niche, count=2)
    print_posts(posts)

    add_to_history("LinkedIn", topic, tone)
    ask_save(posts, "linkedin_posts", topic, tone, length, niche, {"linkedin": posts})


def handle_multi():
    """Generate all content types at once."""
    print()
    header("MULTI GENERATE — ALL PLATFORMS")
    print("  Generates: 3 captions + 3 YouTube titles + 2 LinkedIn posts")
    print()
    print("  Enter TOPIC:")

    topic  = get_topic()
    tone   = pick_tone()
    length = pick_length()
    niche  = pick_niche()

    print("\n  [Generating all content...]\n")
    all_results = generate_all(topic, tone, length, niche)

    print_captions(all_results["instagram"])
    print_titles(all_results["youtube"])
    print_posts(all_results["linkedin"])

    add_to_history("Multi", topic, tone)
    ask_save(all_results, "multi_content", topic, tone, length, niche, all_results)


def handle_history():
    """Display session history."""
    print()
    header("SESSION HISTORY")
    if not session_history:
        print("  No history yet. Generate some content first!")
    else:
        for i, entry in enumerate(reversed(session_history), 1):
            print(f"  {i}. [{entry['time']}] {entry['type']} | Topic: \"{entry['topic']}\" | Tone: {entry['tone']}")
    divider("-", 50)


# ──────────────────────────────────────────────────────────────
# MAIN LOOP
# ──────────────────────────────────────────────────────────────

def main():
    """Main entry point — runs the CLI loop until user exits."""
    print_banner()

    while True:
        show_main_menu()

        choice = input("\n  >> Your choice (1-6): ").strip()

        if choice == "1":
            handle_instagram()
        elif choice == "2":
            handle_youtube()
        elif choice == "3":
            handle_linkedin()
        elif choice == "4":
            handle_multi()
        elif choice == "5":
            handle_history()
        elif choice == "6":
            print()
            divider()
            print("  Thank you for using AI Content Generator Pro!")
            print("  Keep creating amazing content. Goodbye!")
            divider()
            print()
            break
        else:
            print(f"\n  [!] '{choice}' is not valid. Please enter 1 to 6.")


# Run main() only when this file is executed directly
if __name__ == "__main__":
    main()
