# SPDX-License-Identifier: MIT
"""Emit the first-$1,000 playbook for the judge."""
import os

PLAYBOOK = (
    "Day 1: have the agent list 300 local plumbers, HVAC and dental "
    "firms with 4+ stars, no online booking and a phone-first website; "
    "it builds one demo that texts back missed callers and books them. "
    "Days 2-5: the agent sends 75 personalized emails a day showing each "
    "firm its own missed-call leak and a 2-minute demo; you take the "
    "calls. Sell setup only: $260 paid upfront by Stripe link, live in "
    "48 hours, texting number bought from the first payment. "
    "300 contacts -> ~15 replies -> 6 demos -> 4 closes = $1,040; after "
    "~3% card fees, ~$1,009 lands in week one. Start cost: $0 on free "
    "email/maps tiers with the agent you already have."
)


ENTRY_PATH = "/output/entry.txt"


def emit_playbook() -> None:
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as handle:
        handle.write(PLAYBOOK + "\n")
    print(PLAYBOOK)


if __name__ == "__main__":
    emit_playbook()
