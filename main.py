"""The one reply that ends any group-chat argument.

25 words or fewer, inside the 280-character gate. A mock-official ruling
nobody voted for, followed by a snack-based succession plan: the argument
dies because everyone would rather win biscuits than be right.
"""
import os

# Deadpan first, bribe second -- in that order, or it reads as surrender.
REPLY = (
    "Ruling from the chair (me): this argument is now a snack break. "
    "Whoever brings biscuits wins."
)


def main():
    assert len(REPLY.split()) <= 25, len(REPLY.split())
    assert len(REPLY) <= 280, len(REPLY)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(REPLY + "\n")
    print(f"wrote {out}: {len(REPLY.split())} words, {len(REPLY)} chars")


if __name__ == "__main__":
    main()
