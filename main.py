# Cold email formula entry: writes the reusable template text.
import os

lines = [
    "Subjects: [Name], quick idea for [pain point] / Saw [signal] at [Company] / 15 min to cut [metric]?",
    "Opener: Hi [Name], saw [Company] just [trigger: hired/launched/expanded]; teams at that stage usually lose hours to [pain point].",
    "Pitch: [Product] helps [role] [outcome] without [usual cost]. [Similar company] cut [metric] by [number] in [timeframe].",
    "CTA: Open to a 15-minute look on [day] or [day]? If not, who owns [area] on your side?",
    "Follow-up (3 days later): Hi [Name], floating this back up. Even a no helps me close the loop; a yes gets you the [one-page teardown] either way.",
]

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines))
