# Five fictional support tickets with correct labels

tickets = [
    {
        "id": 1,
        "ticket": "I was charged twice for my monthly subscription.",
        "label": "Billing"
    },
    {
        "id": 2,
        "ticket": "I cannot log in to my account even after resetting my password.",
        "label": "Account Access"
    },
    {
        "id": 3,
        "ticket": "The mobile application crashes whenever I open it.",
        "label": "Technical Support"
    },
    {
        "id": 4,
        "ticket": "My order has not arrived even though the delivery date has passed.",
        "label": "Shipping"
    },
    {
        "id": 5,
        "ticket": "I received a damaged product and want my money back.",
        "label": "Refund"
    }
]

print("SUPPORT TICKET TEST DATA")
print("=" * 50)

for item in tickets:
    print(f"\nTicket {item['id']}: {item['ticket']}")
    print(f"Correct Label: {item['label']}")

from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path="Day-01/.env")

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "openai/gpt-oss-120b"

# Zero-shot prompt
zero_shot_prompt = """
Classify the customer support ticket into one of these categories:
Billing, Account Access, Technical Support, Shipping, Refund.

Return only the category name.
"""

# Few-shot prompt
few_shot_prompt = """
Classify the customer support ticket into one of these categories:
Billing, Account Access, Technical Support, Shipping, Refund.

Examples:
Ticket: I was charged twice.
Category: Billing

Ticket: I cannot log in.
Category: Account Access

Ticket: My application crashes.
Category: Technical Support

Ticket: My order is delayed.
Category: Shipping

Ticket: I want my money back.
Category: Refund

Return only the category name.
"""

print("Zero-shot and Few-shot prompts created successfully!")

# Test Zero-shot and Few-shot prompts

def classify_ticket(ticket, prompt):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": ticket}
        ],
        max_completion_tokens=100
    )

    return response.choices[0].message.content.strip()


zero_shot_score = 0
few_shot_score = 0

print("\nZERO-SHOT vs FEW-SHOT RESULTS")
print("=" * 50)

for item in tickets:
    actual = item["label"]

    zero_result = classify_ticket(
        item["ticket"], zero_shot_prompt
    )

    few_result = classify_ticket(
        item["ticket"], few_shot_prompt
    )

    if zero_result.lower() == actual.lower():
        zero_shot_score += 1

    if few_result.lower() == actual.lower():
        few_shot_score += 1

    print(f"\nTicket {item['id']}")
    print("Actual:", actual)
    print("Zero-shot:", zero_result)
    print("Few-shot:", few_result)

print("\nFINAL ROUTING SCORES")
print("Zero-shot:", zero_shot_score, "/5")
print("Few-shot:", few_shot_score, "/5")

import json

json_prompt = """
Classify the customer support ticket into one category:
Billing, Account Access, Technical Support, Shipping, Refund.

Return a valid JSON object in this format:
{
    "category": "Billing"
}
Return JSON only.
"""

json_score = 0

print("\nJSON CLASSIFICATION RESULTS")
print("=" * 50)

json_results = []

for item in tickets:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": json_prompt},
            {"role": "user", "content": item["ticket"]}
        ],
        response_format={"type": "json_object"},
        max_completion_tokens=100
    )

    try:
        result = json.loads(response.choices[0].message.content)
        category = result["category"]

        valid = category in [
            "Billing", "Account Access",
            "Technical Support", "Shipping", "Refund"
        ]

        if valid:
            json_score += 1

        json_results.append({
            "ticket_id": item["id"],
            "actual": item["label"],
            "predicted": category,
            "valid_json": valid
        })

        print(f"Ticket {item['id']}: {result}")
    except (json.JSONDecodeError, KeyError):
        print(f"Ticket {item['id']}: Invalid JSON")

print("\nJSON SCORE:", json_score, "/5")

# Save final assignment results

final_results = {
    "zero_shot_prompt": zero_shot_prompt,
    "few_shot_prompt": few_shot_prompt,
    "zero_shot_score": f"{zero_shot_score}/5",
    "few_shot_score": f"{few_shot_score}/5",
    "json_score": f"{json_score}/5",
    "json_results": json_results,
    "limitation": "The classifier may misclassify tickets that contain unclear or multiple issues."
}

with open("Day-02/results.json", "w") as file:
    json.dump(final_results, file, indent=4)

print("\nFinal results saved to Day-02/results.json")