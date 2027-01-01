"""Edition 47 Build of the Week: see reranking change an order.

Stage 1 (fast, cheap): score each passage by how many query words it
contains at all. This stands in for keyword or vector search: it can be
done ahead of time and it is rough.

Stage 2 (slow, careful): score each query-passage pair by reading them
together. Here that means counting query phrases that appear in the
passage in order, plus a bonus when the passage answers the question's
key phrase directly. Real systems use a cross-encoder model for this;
the point of the exercise is the shape of the pipeline, not the scorer.

Run: python3 rerank_demo.py
Standard library only. About 20 minutes including reading the notes.
"""

QUESTION = "how do I reset the password for the billing portal"

PASSAGES = [
    # id, text
    ("P1", "Password reset for the billing portal: open Settings, choose "
           "Security, then Reset password and follow the email link."),
    ("P2", "Our billing portal accepts Visa, Mastercard and bank transfer. "
           "Invoices are issued on the first of each month."),
    ("P3", "To reset your password, use the link on the sign-in page. "
           "The link expires after 30 minutes."),
    ("P4", "Portal security settings include two-factor sign-in, session "
           "timeouts and an audit log of every password change."),
    ("P5", "If you are locked out of the billing portal, contact support "
           "with your account number and we will verify your identity."),
    ("P6", "The marketing portal password policy requires twelve "
           "characters, one number and one symbol."),
]


def stage1_score(question, text):
    """Cheap: count distinct query words present anywhere in the passage."""
    qwords = set(question.lower().split())
    words = set(text.lower().replace(",", " ").replace(".", " ").split())
    return len(qwords & words)


def stage2_score(question, text):
    """Careful: read the pair together. Reward query phrases that appear
    in order, and an exact hit on the question's key phrase."""
    q = question.lower()
    t = text.lower()
    score = 0
    # bigrams and trigrams of the question, in order
    words = q.split()
    for n in (3, 2):
        for i in range(len(words) - n + 1):
            phrase = " ".join(words[i:i + n])
            if phrase in t:
                score += n
    if "reset the password" in t or "reset your password" in t:
        score += 5
    if "billing portal" in t and ("reset" in t):
        score += 3
    return score


def main():
    first = sorted(PASSAGES, key=lambda p: -stage1_score(QUESTION, p[1]))
    second = sorted(PASSAGES, key=lambda p: -stage2_score(QUESTION, p[1]))

    print("Question:", QUESTION)
    print("\nStage 1 order (fast word overlap):")
    for pid, text in first:
        print(f"  {pid}  score={stage1_score(QUESTION, text)}  {text[:60]}...")
    print("\nStage 2 order (pair-by-pair re-score):")
    for pid, text in second:
        print(f"  {pid}  score={stage2_score(QUESTION, text)}  {text[:60]}...")

    top1 = [pid for pid, _ in first[:3]]
    top2 = [pid for pid, _ in second[:3]]
    changed = sum(1 for a, b in zip(top1, top2) if a != b)
    print(f"\nTop 3 after stage 1: {top1}")
    print(f"Top 3 after stage 2: {top2}")
    print(f"Positions changed in the top 3: {changed} of 3")
    print("\nThe limit: stage 2 only reorders what stage 1 returned. "
          "A passage stage 1 never returns can never be promoted.")


if __name__ == "__main__":
    main()
