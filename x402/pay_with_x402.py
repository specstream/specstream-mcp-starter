"""One fast search paid in USDC with x402, no SpecStream account. The client example of specstream.ai/x402.

    pip install "x402[evm,httpx]"
    PAYER_KEY=0x... python pay_with_x402.py

PAYER_KEY is the private key of a wallet holding USDC on Base, Arbitrum or Polygon. A fast search costs $0.002.
"""

import asyncio
import os

from eth_account import Account
from x402 import x402Client
from x402.http.clients import wrapHttpxWithPayment
from x402.mechanisms.evm.exact import register_exact_evm_client
from x402.mechanisms.evm.signers import EthAccountSigner


async def main():
    client = x402Client()
    signer = EthAccountSigner(Account.from_key(os.environ["PAYER_KEY"]))
    register_exact_evm_client(client, signer)
    async with wrapHttpxWithPayment(client, timeout=60) as http:
        r = await http.get("https://api.specstream.ai/v1/web-search",
                           params={"q": "Who is the CEO of Stripe?", "speed": "fast"})
        print(r.json()["data"]["answer"])


asyncio.run(main())
