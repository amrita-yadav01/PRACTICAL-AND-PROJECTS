import random

subjects = [
    "Local man",
    "Talking cat",
    "Confused scientist",
    "Celebrity chef",
    "High school student",
    "Mayor",
    "AI robot",
    "Elderly woman",
    "Alien visitor",
    "Time traveler",
    "Influencer",
    "Fitness coach",
    "Gamer",
    "Kindergarten teacher",
    "Billionaire"
]

actions = [
    "accidentally invents teleportation",
    "claims to have seen a ghost",
    "wins lottery twice",
    "opens world’s smallest café",
    "loses phone on the moon",
    "teaches dog to code",
    "crashes wedding with parrot",
    "discovers new color",
    "gets trapped in vending machine",
    "confesses love to chatbot",
    "builds house using Lego only",
    "becomes internet meme overnight",
    "breaks world record for napping",
    "finds secret tunnel under bed",
    "replaces boss with AI"
]

places_or_things = [
    "in New York subway",
    "at local supermarket",
    "inside the school library",
    "during a live interview",
    "on Mars",
    "inside virtual reality",
    "in underwater city",
    "at donut shop",
    "on Instagram Live",
    "during spacewalk",
    "in neighbor’s backyard",
    "at tech conference",
    "inside haunted mansion",
    "in zoo gift shop",
    "while filming vlog"
]

print("📰 Welcome to the Fake News Headline Generator!\n")

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    thing = random.choice(places_or_things)

    headline = f"FAKE HEADLINE: {subject} {action} {thing}."
    print("\n" + headline)

    ask = input("\nDo you want another headline? (yes/no): ").strip().lower()
    if ask != "yes":
        print("\nThanks for using the Fake News Generator! 🗞️")
        break
