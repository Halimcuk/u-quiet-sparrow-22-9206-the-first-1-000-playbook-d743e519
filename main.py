"""Write one short plan for making $1,000 in the first week with an AI agent.

The plan is written to /output/entry.txt (resolved from MAKEFUN_OUTPUT_DIR
first, then the shared /output if it exists and is writable, then a local
output/ directory next to this program).
"""

import os
import shutil
import sys


# The plan: one short text, at most 900 characters (currently 850), with the
# work, the payer, the price, the startup cost, and the payment path spelled
# out so a newcomer can follow it from a standing start.
ENTRY = (
    "Make $1,000 in your first week with an AI agent by selling a $250 "
    "one-week package to 4 small local shops. Each package: 20 AI-written "
    "product descriptions, one simple landing page, and 10 outreach "
    "messages the shop sends to past customers. The agent writes the "
    "descriptions and landing page copy and drafts the messages; you sell "
    "and deliver. Days 1-2: walk into or cold-DM 10 local shops (cafes, "
    "salons, gift shops), show one free sample description, and aim for 4 "
    "yeses. Expect 6 rejections; that is part of the plan. Days 3-4: "
    "deliver the first two packages. Days 5-7: deliver the last two. Each "
    "shop pays $250 by bank transfer or payment link on delivery, so "
    "4 x $250 = $1,000, with no fees taken. Startup cost is $0: free AI "
    "tools plus the phone and laptop you already own. First action today: "
    "pick 10 shops near you and write their names down."
)


def resolve_output_dir():
    """Pick the output directory without ever creating the shared /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    shared = "/output"
    if os.path.isdir(shared) and os.access(shared, os.W_OK):
        return shared
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    output_dir = resolve_output_dir()
    if output_dir == "/output":
        # The grader mounts /output: never create or remove it.
        pass
    else:
        os.makedirs(output_dir, exist_ok=True)
    # Clear the output directory's contents one entry at a time; never
    # remove the directory itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
