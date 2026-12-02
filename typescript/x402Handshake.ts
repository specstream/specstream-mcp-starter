// The x402 handshake for one fast search, in TypeScript. Node 18+ (global fetch), no key, no payment.
//   npx tsx x402Handshake.ts "who is the CEO of Stripe"
// Step 1 here: call with no key and read what the wallet is asked to sign. Step 2, signing, is done by any
// x402 v2 client (https://docs.x402.org); send the same request again with the payment in PAYMENT-SIGNATURE.

const SEARCH = "https://api.specstream.ai/v1/web-search";

interface Offer {
  scheme: string;
  network: string;
  amount: string;
}

export async function paymentRequired(query: string): Promise<{ url: string; accepts: Offer[]; raw: unknown }> {
  const url = `${SEARCH}?${new URLSearchParams({ q: query, speed: "fast" })}`;
  const response = await fetch(url);
  if (response.status !== 402) throw new Error(`expected 402, got ${response.status}`);
  const header = response.headers.get("PAYMENT-REQUIRED") ?? "";
  const raw = JSON.parse(Buffer.from(header, "base64").toString("utf8"));
  return { url, accepts: raw.accepts ?? [], raw };
}

const query = process.argv.slice(2).join(" ") || "who is the CEO of Stripe";
paymentRequired(query).then(({ accepts }) => {
  for (const offer of accepts) {
    console.log(`${offer.scheme} on ${offer.network}: ${offer.amount} USDC base units`);
  }
});
