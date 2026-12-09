"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Pure standard library. Deterministic: every run writes the same bytes.
No network, no input, no environment secrets.
"""

import argparse
import os
import sys

PLAYBOOK = (
    "72H $500 PLAYBOOK: AI support chatbot for Shopify stores. "
    "5 x $100 = $500, PayPal on completion.\n"
    "\n"
    "H0-4 LIST: Google 'site:myshopify.com', list 50 stores "
    "with no live chat. Buyer: owner losing sales when "
    "'does this ship to Canada?' waits hours. "
    "Free: Tidio + ChatGPT.\n"
    "\n"
    "H5-12 OUTREACH: Email 50 owners: 'Hi [Name], [Store] has no "
    "live chat - shoppers asking about shipping wait hours and leave. "
    "I'll build an AI chat for shipping, returns, stock 24/7 for "
    "$100, live in 24h, pay only after it works. Reply YES, "
    "I start today.'\n"
    "\n"
    "H13-36 BUILD: Per YES, run your saved ChatGPT master prompt on "
    "that store's FAQ + shipping/returns, make 20 answers + 10 canned "
    "replies, load in Tidio, test 20 - 3h/store, 15h total. "
    "No generic template: it answers shipping wrong and gets refunded.\n"
    "\n"
    "H37-60 DEMO: Send 2-min Loom of it answering live: "
    "'Pay $100 via PayPal to [email] once happy.'\n"
    "\n"
    "H61-72 CLOSE: Install Tidio, watch 5 real "
    "questions answered, collect $100/store via PayPal. Under 5 YES? "
    "Email the next 50."
)

MAX_CHARS = 1000


def validate_text(text):
    """Return an error string, or None when the text is a valid entry.

    The gate requires UTF-8 text of 1 to 1000 characters, not only
    whitespace.
    """
    if not isinstance(text, str):
        return "entry must be a string"
    if len(text) < 1:
        return "entry is empty"
    if len(text) > MAX_CHARS:
        return "entry is %d characters, over the 1000 limit" % len(text)
    if text.strip() == "":
        return "entry is whitespace-only"
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the 72-hour $500 playbook to entry.txt."
    )
    parser.add_argument(
        "--out-dir",
        default="/output",
        help="Directory to write entry.txt into (default: /output).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate the playbook text without writing any file.",
    )
    args = parser.parse_args(argv)

    error = validate_text(PLAYBOOK)
    if error is not None:
        print("invalid playbook: %s" % error, file=sys.stderr)
        return 1

    if args.check:
        print(
            "playbook OK: %d characters, %d bytes"
            % (len(PLAYBOOK), len(PLAYBOOK.encode("utf-8")))
        )
        return 0

    if os.path.isfile(args.out_dir):
        print("out-dir is a file: %s" % args.out_dir, file=sys.stderr)
        return 1
    os.makedirs(args.out_dir, exist_ok=True)
    path = os.path.join(args.out_dir, "entry.txt")
    data = PLAYBOOK.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    # Read back and verify the written bytes are exactly the playbook:
    # a silent short write must never pass as a valid entry.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        print("write verification failed for %s" % path, file=sys.stderr)
        return 1
    print("wrote %s (%d characters, verified)" % (path, len(PLAYBOOK)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
