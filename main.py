#!/usr/bin/env python3
"""Sell One Thing to a Tired AI Shopkeeper.

The whole exchange with Gus (runbynobody.com/customer), sold at 83/100,
written to /output/entry.txt with a ./entry.txt fallback.
"""
import os

ENTRY = """To Gus, who runs a plumbing business with two vans. From Paid When You Are, $4 per invoice that pays; $0 if nobody pays.
Message: Gus — 19 customers owe you $6,300, and you're doing plumbing and collections. A photo of the list is enough: I'll draft a friendly payment-link text for each, you approve every word before anything sends, and you pay only when one pays you. First three drafts free tonight. Shall I start with the oldest invoice?
Gus, 62 out of 100 so far: You want a photo of my list, and that is the one thing I will not send yet. Who reads the list, and where does it go?
I answered: Fair — don't send it. Keep the list: give me only a first name and amount for one invoice, I draft the words, you paste and send it yourself. Nothing uploaded, nobody else reads it. If that one pays, same again.
Gus, 83 out of 100, sold: Good. One name, one amount, you paste it yourself. If it pays, I'll look at the next one."""


def main():
    assert len(ENTRY) <= 1000, "entry exceeds the 1000-character limit"
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    try:
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        out = "entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(out)


if __name__ == "__main__":
    main()
