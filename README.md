# SpecStream MCP starter

Copy-paste configs that connect Claude, Cursor, Windsurf, Codex and ChatGPT to the [SpecStream](https://specstream.ai/?src=gh-mcp) MCP server, plus an x402 example for agents that pay per call in USDC.

**Server:** `https://api.specstream.ai/mcp` (Streamable HTTP). Sign in with OAuth when your client offers it, or send your SpecStream API key as `Authorization: Bearer <key>`.

What an agent gets: `search_web` for live answers with a source on every result, `read_pages` for the text of any page, and `compile` with `quote_capacity_work` for complete lists (every match, the same facts on each row, a source URL for each value), run on the user's approved maximum.

## Claude Code

```bash
claude mcp add --transport http specstream https://api.specstream.ai/mcp
# or with a key
claude mcp add --transport http specstream https://api.specstream.ai/mcp \
  --header "Authorization: Bearer YOUR_SPECSTREAM_API_KEY"
```

## Claude (web and desktop)

Settings, Connectors, Add custom connector, then paste `https://api.specstream.ai/mcp` and sign in. For a local config file, use [`configs/claude_desktop_config.json`](configs/claude_desktop_config.json), which runs the stdio bridge `specstream-mcp-stdio` with `uvx`.

## Cursor

Put [`configs/cursor.mcp.json`](configs/cursor.mcp.json) in `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project) and set `SPECSTREAM_API_KEY`. Leave out `headers` to sign in with OAuth instead.

## Windsurf

Open Cascade's MCP menu, choose Open MCP config file, and merge the `specstream` entry of [`configs/windsurf.mcp_config.json`](configs/windsurf.mcp_config.json). Windsurf fills `${env:SPECSTREAM_API_KEY}` in `serverUrl` and `headers` from your environment. Leave out `headers` to sign in with OAuth.

## Codex

```bash
codex mcp add specstream --url https://api.specstream.ai/mcp
codex mcp login specstream --no-browser
```

Or add [`configs/codex.config.toml`](configs/codex.config.toml) to `~/.codex/config.toml`. Its second block makes Codex ask before a paid list run starts.

## ChatGPT

In ChatGPT's connector settings, add a custom connector with the URL `https://api.specstream.ai/mcp` and sign in with your SpecStream account. Guide: [specstream.ai/docs/mcp/chatgpt](https://specstream.ai/docs/mcp/chatgpt).

## Search only

`https://api.specstream.ai/mcp?tools=search` lists only `search_web`, `read_pages`, `list_web_searches` and `get_web_search`, in 17 KB of tool definitions. Presets: `search`, `extract`, `research`, `browser`, `lists`. See [`configs/search-only.mcp.json`](configs/search-only.mcp.json).

## Agents with a wallet: x402

An agent with no account can buy one search or one page read at a time in USDC on Base, Arbitrum or Polygon. Call `GET https://api.specstream.ai/v1/web-search?q=...` with no key, take the `402` and its `PAYMENT-REQUIRED` header, sign it with any x402 v2 client and send the request again. A fast search costs $0.002 this way. [`x402/pay_with_x402.py`](x402/pay_with_x402.py) pays for one search with the `x402` Python client; [`x402/pay_per_call.py`](x402/pay_per_call.py) and [`typescript/x402Handshake.ts`](typescript/x402Handshake.ts) show the handshake step by step; the machine readable terms are at [api.specstream.ai/.well-known/x402](https://api.specstream.ai/.well-known/x402) and the guide at [specstream.ai/x402](https://specstream.ai/x402).

## Prices

New accounts get $2 of free credit, which is 2,000 fast searches, with no card. Fast search is $1 per 1,000 calls at a 937 ms median. The Monthly Pro Pass is $49 a month: 5,000 ready list rows a month and $49 of API credit. [specstream.ai/pricing](https://specstream.ai/pricing)

## Links

* MCP docs: [specstream.ai/docs/mcp](https://specstream.ai/docs/mcp)
* Moving from Tavily, Exa, Firecrawl or Bing: [specstream.ai/migrate](https://specstream.ai/migrate)

## Compare and switch

* Side by side: [SerpApi alternative](https://specstream.ai/alternatives/serpapi), [Exa alternative](https://specstream.ai/alternatives/exa), [Tavily alternative](https://specstream.ai/alternatives/tavily), [Firecrawl alternative](https://specstream.ai/alternatives/firecrawl)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* EU compliance data on the same key: [DORA Register of Information template](https://specstream.ai/dora-register-of-information-template), [NIS2 vendor monitoring](https://specstream.ai/nis2-vendor-monitoring), [EU AI Act vendor inventory](https://specstream.ai/eu-ai-act-vendor-inventory) and [due diligence answers](https://specstream.ai/compliance-ddq)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder), and open samples with DOIs: [SpecStream tools](https://zenodo.org/records/23904369) and [Open Web Authority 100K](https://zenodo.org/records/24798026)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT
