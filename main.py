# Trigger-proof-ask cold email formula, any product.
import os

ENTRY = """SUBJECTS (pick one)
1. [Name], [trigger] -> [result]?
2. Quick idea for [Company]'s [pain]
3. [Peer] cut [pain] by [number]%

OPENER
Hi [Name], saw [Company] [trigger: hired/launched/expanded]. Teams at that stage usually feel [pain] first. We help [role] teams get [result] without [costly workaround].

PROOF + ASK
[Peer company] used [product] to [specific result] in [timeframe]. Worth a 15-min look at how it'd work for [Company]? Reply "send" and I'll share the 2-min teardown first, no deck.

FOLLOW-UP (day 3)
[Name], floating this up: if [pain] isn't a priority, say so and I'll close the loop. If it is, Tue or Thu for 15 minutes?

SWAP GUIDE
[trigger]=one true fact about them. [pain]=their cost in time/money. [result]=one number. Works for SaaS, services, hardware: change nouns, keep the trigger-proof-ask spine."""

# Write the entry exactly as judged.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
