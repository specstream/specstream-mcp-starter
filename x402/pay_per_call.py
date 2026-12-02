"""An agent with a USDC wallet and no SpecStream account: the x402 handshake for one fast search.

    python pay_per_call.py "who is the CEO of Stripe"

1. Call the Search API with no key. It answers 402 with a PAYMENT-REQUIRED header: x402's `exact` scheme at the
   call's fixed price in USDC on Base, Arbitrum or Polygon.
2. Sign that requirement with any x402 v2 client (https://docs.x402.org) and send the same request again with the
   payment in PAYMENT-SIGNATURE.
3. The answer comes back with a PAYMENT-RESPONSE header naming the transaction.

This script does step 1 and prints what the wallet is asked to sign. Plug your x402 client's signer into sign().
Standard library only.
"""

import base64
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

URL = "https://api.specstream.ai/v1/web-search"


def payment_required(query: str) -> tuple[str, dict]:
    url = f"{URL}?{urllib.parse.urlencode({'q': query, 'speed': 'fast'})}"
    try:
        urllib.request.urlopen(url, timeout=30)
    except urllib.error.HTTPError as answer:
        if answer.code != 402:
            raise
        header = answer.headers.get("PAYMENT-REQUIRED") or ""
        return url, json.loads(base64.b64decode(header + "=" * (-len(header) % 4)))
    raise RuntimeError("expected 402 Payment Required")


def sign(requirement: dict) -> str:
    """Return the PAYMENT-SIGNATURE value from your x402 v2 client and wallet."""
    raise NotImplementedError("connect an x402 v2 client here: https://docs.x402.org")


def paid_search(query: str) -> dict:
    url, requirement = payment_required(query)
    request = urllib.request.Request(url, headers={"PAYMENT-SIGNATURE": sign(requirement)})
    with urllib.request.urlopen(request, timeout=30) as answer:
        print("settled:", answer.headers.get("PAYMENT-RESPONSE"))
        return json.load(answer)


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or "who is the CEO of Stripe"
    url, requirement = payment_required(query)
    for offer in requirement.get("accepts", []):
        print(f"{offer.get('scheme')} on {offer.get('network')}: {offer.get('amount')} (USDC base units)")
    print("\nFull requirement to sign:\n" + json.dumps(requirement, indent=2)[:2000])
