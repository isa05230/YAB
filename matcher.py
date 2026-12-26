# matcher.py — Sample logic loop for Teen Activity & Skill-Share Hub (Ages 13–18)
# Uses 100% fake sample data.

# 1. Sample database of activities, clubs, and lessons
activities = [
    {
        "title": "Intro to Python Loops",
        "interest": "coding",
        "skill": "beginner",
        "budget": "free",
        "type": "nonprofit",
        "score": 10,
    },
    {
        "title": "Weekend Chess Club",
        "interest": "chess",
        "skill": "beginner",
        "budget": "free",
        "type": "school_club",
        "score": 10,
    },
    {
        "title": "Park Tennis Drills",
        "interest": "tennis",
        "skill": "intermediate",
        "budget": "low",
        "type": "lesson",
        "score": 10,
    },
    {
        "title": "Digital Sketching Workshop",
        "interest": "art",
        "skill": "beginner",
        "budget": "low",
        "type": "lesson",
        "score": 10,
    },
    {
        "title": "Mini CTF Cyber Puzzles",
        "interest": "coding",
        "skill": "intermediate",
        "budget": "free",
        "type": "nonprofit",
        "score": 10,
    },
]

# 2. Sample user state (no real personal info)
user_state = {
    "tutorial_credits": 0,
    "pending_parent_approvals": [],
}


# 3. Lesson & Activity Filterer
def match_activities(interest, skill, max_budget):
    """Filters sample activities by interest, skill level, and budget."""
    budget_order = {"free": 0, "low": 1, "any": 2}
    user_budget_level = budget_order.get(max_budget.lower(), 2)

    matches = []
    for item in activities:
        item_budget_level = budget_order.get(item["budget"].lower(), 2)
        if (
            item["interest"] == interest.lower()
            and item["skill"] == skill.lower()
            and item_budget_level <= user_budget_level
        ):
            matches.append(item)

    # Sort matches by feedback score (highest first)
    matches.sort(key=lambda x: x["score"], reverse=True)
    return matches


# 4. Feedback Loop (adjusts match score)
def submit_feedback(title, rating):
    """
    rating options: 'just right', 'too easy', 'too hard'
    """
    for item in activities:
        if item["title"] == title:
            if rating == "just right":
                item["score"] += 2
            elif rating in ("too easy", "too hard"):
                item["score"] -= 1
            return f"Feedback saved for '{title}'. New score: {item['score']}"
    return "Activity not found."


# 5. Mock Parent-Approval Flow (no teen DMs or public PII)
def request_parent_approval(title):
    """Adds an activity to the linked parent's approval queue."""
    user_state["pending_parent_approvals"].append(title)
    return f"Mockup: Request for '{title}' sent to linked parent view for approval."


# 6. Tutorial Exchange Credit Counter
def submit_tutorial(tutorial_title):
    """Earns 1 credit for submitting a faceless sample tutorial link."""
    user_state["tutorial_credits"] += 1
    return (
        f"Tutorial '{tutorial_title}' submitted! "
        f"Credits: {user_state['tutorial_credits']} (Library unlocked)"
    )


def can_view_tutorials():
    return user_state["tutorial_credits"] >= 1


# --- Quick Demo Run ---
if __name__ == "__main__":
    print("=== Match Quiz Results ===")
    results = match_activities(interest="coding", skill="beginner", max_budget="free")
    if results:
        for r in results:
            print(f"- {r['title']} ({r['type']}, {r['budget']}, score: {r['score']})")
    else:
        print("No exact matches yet — try expanding your budget or skill filter.")

    print("\n=== Feedback Loop ===")
    print(submit_feedback("Intro to Python Loops", "just right"))

    print("\n=== Parent Approval Flow ===")
    print(request_parent_approval("Intro to Python Loops"))

    print("\n=== Tutorial Exchange ===")
    print("Can view tutorials before submitting?", can_view_tutorials())
    print(submit_tutorial("Screen-Recorded Python For-Loops"))
    print("Can view tutorials after submitting?", can_view_tutorials())
