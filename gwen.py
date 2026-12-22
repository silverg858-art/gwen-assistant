import json
import os
import random
from datetime import datetime

# ==========================================
# GWEN V1.0 - PERSONAL AI ASSISTANT
# ==========================================

MEMORY_FILE = "gwen_memory.json"


# ==========================================
# MEMORY SYSTEM
# ==========================================

def default_memory():
    return {
        "facts": {},
        "preferences": {},
        "conversations": [],
        "goals": [],
        "tasks": []
    }


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return default_memory()

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            memory = default_memory()
            memory["conversations"] = data
            return memory

        if isinstance(data, dict):
            memory = default_memory()

            for key in memory:
                if key in data and isinstance(data[key], type(memory[key])):
                    memory[key] = data[key]

            return memory

    except (json.JSONDecodeError, OSError, TypeError):
        print("Gwen: I had trouble reading my memory file.")

    return default_memory()


memory = load_memory()


def save_memory():
    try:
        with open(MEMORY_FILE, "w", encoding="utf-8") as file:
            json.dump(memory, file, indent=4, ensure_ascii=False)
    except OSError:
        print("Gwen: I couldn't save my memory.")


# ==========================================
# INTRODUCTION
# ==========================================

def introduction():
    print("\n" + "=" * 42)
    print("          GWEN V1.0")
    print("     Your Personal AI Assistant")
    print("=" * 42)
    print("Hello! I'm Gwen.")
    print("I'm here to learn, remember, and grow with you.")
    print("Type 'help' to see what I can do.")
    print("Type 'exit' to close our conversation.")
    print("=" * 42 + "\n")


# ==========================================
# LEARNING
# ==========================================

def teach(information):
    if "=" not in information:
        print("Gwen: Teach me like this:")
        print("teach: topic = information")
        return

    topic, fact = information.split("=", 1)

    topic = topic.strip().lower()
    fact = fact.strip()

    if not topic or not fact:
        print("Gwen: Please give me both a topic and information.")
        return

    memory["facts"][topic] = fact
    save_memory()

    print(f"Gwen: I'll remember that {topic} is {fact}.")


def remember(information):
    if "=" not in information:
        print("Gwen: Use this format: remember: topic = information")
        return

    topic, fact = information.split("=", 1)
    topic = topic.strip().lower()
    fact = fact.strip()

    if topic and fact:
        memory["facts"][topic] = fact
        save_memory()
        print(f"Gwen: I've saved that information about {topic}.")


def recall(topic):
    topic = topic.strip().lower()

    if topic in memory["facts"]:
        print(f"Gwen: {topic} is {memory['facts'][topic]}.")
    elif topic in memory["preferences"]:
        print(f"Gwen: Your preference for {topic} is {memory['preferences'][topic]}.")
    else:
        print("Gwen: I don't remember anything about that yet.")


def set_preference(information):
    if "=" not in information:
        print("Gwen: Use preference: topic = your preference")
        return

    topic, value = information.split("=", 1)
    topic = topic.strip().lower()
    value = value.strip()

    if topic and value:
        memory["preferences"][topic] = value
        save_memory()
        print(f"Gwen: I'll remember your preference for {topic}.")


# ==========================================
# GOALS
# ==========================================

def add_goal(goal):
    if goal:
        memory["goals"].append(goal)
        save_memory()
        print("Gwen: I've added that goal.")


def show_goals():
    print("\nGwen: Here are your goals:")

    if not memory["goals"]:
        print("You haven't given me any goals yet.")
        return

    for number, goal in enumerate(memory["goals"], 1):
        print(f"{number}. {goal}")


# ==========================================
# TASKS
# ==========================================

def add_task(task):
    if task:
        memory["tasks"].append({
            "task": task,
            "completed": False
        })
        save_memory()
        print("Gwen: I've added that task.")


def show_tasks():
    print("\nGwen: Here are your tasks:")

    if not memory["tasks"]:
        print("You don't have any tasks yet.")
        return

    for number, item in enumerate(memory["tasks"], 1):
        status = "Done" if item["completed"] else "Pending"
        print(f"{number}. {item['task']} [{status}]")


def complete_task(number):
    try:
        index = int(number) - 1

        if 0 <= index < len(memory["tasks"]):
            memory["tasks"][index]["completed"] = True
            save_memory()
            print("Gwen: Task completed!")
        else:
            print("Gwen: I couldn't find that task.")

    except ValueError:
        print("Gwen: Please give me a task number.")


# ==========================================
# PERSONAL INFORMATION
# ==========================================

def about_me():
    print("\nGwen: Here's what I remember:")

    print("\nFacts:")
    for topic, fact in memory["facts"].items():
        print(f"- {topic}: {fact}")

    print("\nPreferences:")
    for topic, value in memory["preferences"].items():
        print(f"- {topic}: {value}")

    if not memory["facts"] and not memory["preferences"]:
        print("I haven't learned much about you yet.")


# ==========================================
# CONVERSATION HISTORY
# ==========================================

def save_conversation(user_text, gwen_text):
    memory["conversations"].append({
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "user": user_text,
        "gwen": gwen_text
    })

    memory["conversations"] = memory["conversations"][-500:]
    save_memory()


def show_history():
    print("\nGwen: Here's our recent conversation history:")

    if not memory["conversations"]:
        print("We haven't saved any conversations yet.")
        return

    for conversation in memory["conversations"][-10:]:
        if isinstance(conversation, dict):
            print("You:", conversation.get("user", ""))
            print("Gwen:", conversation.get("gwen", ""))
            print()


# ==========================================
# BASIC CONVERSATION BRAIN
# ==========================================

def think(user_text):
    text = user_text.lower().strip()

    # Check whether Gwen knows something relevant
    for topic, fact in memory["facts"].items():
        if topic in text:
            return f"I remember that {topic} is {fact}."

    for topic, value in memory["preferences"].items():
        if topic in text:
            return f"I remember your preference for {topic}: {value}."

    responses = {
        "hello": [
            "Hey! Good to hear from you.",
            "Hello! What are we working on today?",
            "Hey there! How's your day going?"
        ],
        "hi": [
            "Hey! How are you?",
            "Hi! What's on your mind?"
        ],
        "how are you": [
            "I'm doing well! How are you?",
            "I'm here and ready to learn something new."
        ],
        "im good": [
            "That's great! What have you been up to?",
            "Glad to hear it! Anything interesting happening?"
        ],
        "i am good": [
            "That's great! What are we doing today?",
            "Good to hear! Tell me more."
        ],
        "what is your name": [
            "My name is Gwen. I'm your personal AI project."
        ],
        "who are you": [
            "I'm Gwen, your personal AI assistant. I'm still learning and growing."
        ],
        "thank you": [
            "You're welcome!",
            "Anytime!"
        ],
        "thanks": [
            "No problem!",
            "Happy to help."
        ],
        "what can you do": [
            "I can remember information, learn facts, manage goals and tasks, and chat with you."
        ],
        "are you learning": [
            "Yes! You can teach me facts using the teach command. I save them in my memory."
        ]
    }

    for phrase, options in responses.items():
        if phrase in text:
            return random.choice(options)

    return random.choice([
        "That's interesting. Tell me more.",
        "I want to understand that better. Can you explain?",
        "What do you think about it?",
        "Let's explore that idea.",
        "I don't know enough about that yet, but I'd like to learn.",
        "Can you tell me a little more?"
    ])


# ==========================================
# COMMAND SYSTEM
# ==========================================

def process_command(user_text):

    lower = user_text.lower().strip()

    if lower == "help":
        print("""
GWEN COMMANDS

teach: topic = information
remember: topic = information
recall: topic
preference: topic = value

goal: your goal
goals
task: your task
tasks
done: task number

about me
history
help
exit
""")
        return

    elif lower.startswith("teach:"):
        teach(user_text[6:].strip())
        return

    elif lower.startswith("remember:"):
        remember(user_text[9:].strip())
        return

    elif lower.startswith("recall:"):
        recall(user_text[7:].strip())
        return

    elif lower.startswith("preference:"):
        set_preference(user_text[11:].strip())
        return

    elif lower.startswith("goal:"):
        add_goal(user_text[5:].strip())
        return

    elif lower == "goals":
        show_goals()
        return

    elif lower.startswith("task:"):
        add_task(user_text[5:].strip())
        return

    elif lower == "tasks":
        show_tasks()
        return

    elif lower.startswith("done:"):
        complete_task(user_text[5:].strip())
        return

    elif lower == "about me":
        about_me()
        return

    elif lower == "history":
        show_history()
        return

    response = think(user_text)
    print("Gwen:", response)

    save_conversation(user_text, response)


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():
    introduction()

    while True:
        try:
            user_text = input("You: ").strip()

            if not user_text:
                continue

            if user_text.lower() == "exit":
                print("Gwen: I'll be here when you return. Goodbye!")
                save_memory()
                break

            process_command(user_text)

        except KeyboardInterrupt:
            print("\nGwen: Goodbye!")
            save_memory()
            break


# ==========================================
# START GWEN
# ==========================================

if __name__ == "__main__":
    main()


