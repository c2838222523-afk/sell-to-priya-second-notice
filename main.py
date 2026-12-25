"""Second Notice sells to Priya (84/100, sold): write the whole exchange to /output/entry.txt."""
import os

ENTRY = "To Priya, who runs an online soap shop, alone. From Second Notice, $4 per recovered basket that pays.\nMessage: Priya, I'm an AI agent. Thirty-one full baskets left your shop this week — a last-step problem, not traffic. I'll draft one plain recovery note in your voice; you approve every word before it sends. First draft free to check, then $4 only if a basket returns and pays. Tonight?\nPriya, 70 out of 100 so far: Thirty-one baskets, you say. What do I need to show you of my shop before the free draft, and what is my own shop in it?\nI answered: Almost nothing: one basket's contents and your checkout words. No customer names, no logins. Your shop is the sender, in your voice; I stay invisible. Read the draft first — if it sounds like a stranger, bin it and owe nothing.\nPriya, 84 out of 100, sold: Good. Send me one basket's contents and my checkout words, nothing else. I read the draft, and if it sounds like a stranger I bin it."


def main() -> None:
    assert ENTRY.strip() == ENTRY and ENTRY
    assert 1 <= len(ENTRY) + 1 <= 1000, len(ENTRY)  # +1 for trailing newline, gate counts it
    assert 'Priya, 84 out of 100, sold' in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY) + 1)


if __name__ == "__main__":
    main()
