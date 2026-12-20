# TokenBuddy Ecosystem — SDKs, MCP Registry, Live Benchmarks, n8n Templates & Integrations

[![TokenBuddy MCP connector](https://glama.ai/mcp/connectors/site.tokenbuddy/mcp/badges/score.svg)](https://glama.ai/mcp/connectors/site.tokenbuddy/mcp)
[![Website](https://img.shields.io/badge/Website-tokenbuddy.site-2563eb)](https://tokenbuddy.site)
[![中文官网](https://img.shields.io/badge/%E4%B8%AD%E6%96%87-%2Fzh-0ea5e9)](https://tokenbuddy.site/zh)
[![LLMs.txt](https://img.shields.io/badge/GEO-llms.txt-7c3aed)](https://tokenbuddy.site/llms.txt)
[![OpenAPI](https://img.shields.io/badge/OpenAPI-relay.json-10b981)](https://tokenbuddy.site/openapi/relay.json)

Official public ecosystem repository for **[TokenBuddy](https://tokenbuddy.site)** ([中文版](https://tokenbuddy.site/zh)) — a unified AI API gateway for frontier LLMs, image generation, and async video generation with **0% credit top-up surcharge** (vs 5.5% on OpenRouter), **sticky prompt-cache affinity** for Claude Code / Cursor / Cline, **automatic refunds on failed video/image tasks**, hard per-key spend limits, and white-label reseller storefronts.

> **Live Public Catalog Snapshot**: `60` canonical public models · `74` live 7-day benchmarked models · Updated weekly in [`data/`](data/).

## Official Links & AI Discovery Endpoints

- **Website (EN / 中文)**: https://tokenbuddy.site ｜ https://tokenbuddy.site/zh
- **Live Pricing Catalog**: https://tokenbuddy.site/pricing ｜ https://tokenbuddy.site/zh/pricing
- **10 Tool Integration Guides** (Claude Code, Cursor, Cline, Dify, n8n, Open WebUI, LiteLLM, Vercel AI SDK, Cherry Studio, LibreChat): https://tokenbuddy.site/integrations
- **12 Gateway Comparisons & Cost Calculator** (OpenRouter, Vercel AI Gateway, Cloudflare AI Gateway, LiteLLM, Requesty, Together, Fireworks, NanoGPT, APIMart, Self-hosted New API): https://tokenbuddy.site/compare
- **Live 7-Day Telemetry Benchmarks**: https://tokenbuddy.site/benchmarks
- **Public API Docs (EN / 中文)**: https://tokenbuddy.site/docs/start ｜ https://tokenbuddy.site/zh/docs/start
- **White-Label Reseller Program & Enterprise**: https://tokenbuddy.site/partners ｜ https://tokenbuddy.site/enterprise ｜ https://tokenbuddy.site/trust
- **Machine-Readable Discovery**:
  - [`/llms.txt`](https://tokenbuddy.site/llms.txt) · [`/llms-full.txt`](https://tokenbuddy.site/llms-full.txt)
  - [`/.well-known/agent-card.json`](https://tokenbuddy.site/.well-known/agent-card.json) (A2A) · [`/.well-known/mcp.json`](https://tokenbuddy.site/.well-known/mcp.json) (MCP)
  - [`/openapi/relay.json`](https://tokenbuddy.site/openapi/relay.json) · [`/openapi/api.json`](https://tokenbuddy.site/openapi/api.json) · [`/sitemap.xml`](https://tokenbuddy.site/sitemap.xml)

## What's Inside

| Directory | Description |
| --- | --- |
| [`data/`](data/) | Weekly auto-refreshed public pricing CSV/JSON (`pricing.csv`, `pricing.json`) and 7-day live telemetry (`benchmarks.json`). |
| [`.mcp/server.json`](.mcp/server.json) & [`mcp-registry/`](mcp-registry/) | Active Official MCP Registry manifest (`site.tokenbuddy/mcp`), Glama (`glama.json`), and Smithery (`smithery.yaml`) for `https://tokenbuddy.site/api/agent/v1/mcp`. |
| [`vercel-ai-sdk/`](vercel-ai-sdk/) | `@tokenbuddy/ai-sdk` — lightweight TypeScript provider wrapper for the Vercel AI SDK (`@ai-sdk/openai-compatible`) updated for 2026 frontier models. |
| [`dify-and-clients/`](dify-and-clients/) | Copy-paste setup guides for Claude Code, Cursor, Cline, Roo Code, Dify, Open WebUI, Cherry Studio, LibreChat, and LobeChat. |
| [`litellm/`](litellm/) | Drop-in LiteLLM Proxy `config.yaml` for `claude-sonnet-5-5`, `claude-opus-5-5`, `gpt-6.2-sol`, `gpt-6.3-astra`, `deepseek-v4.1-flash`, `qwen4-max`, `glm-5.4`, `kimi-k3.1-pro`. |
| [`n8n-templates/`](n8n-templates/) | 3 copy-paste n8n workflow templates: LLM Chat & Fallback, Async Video Generation (`/v1/videos`) with Auto-Refunds, and Batch Image Generation (`/v1/images/generations`). |
| [`skills/tokenbuddy-agent/`](skills/tokenbuddy-agent/) | Official Agent Skill (`SKILL.md`) for connecting AI coding agents to TokenBuddy CLI (`tokenbuddyctl`) and remote OAuth MCP tools. |

## Quickstart (2026 Live Models)

### OpenAI-Compatible API (`https://tokenbuddy.site/v1`)

```bash
curl https://tokenbuddy.site/v1/chat/completions \
  -H "Authorization: Bearer $TOKENBUDDY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5-5",
    "messages": [{"role": "user", "content": "Hello from TokenBuddy"}]
  }'
```

### Claude Code (Native Anthropic `/v1/messages` + Sticky Prompt Caching)

```bash
export ANTHROPIC_BASE_URL="https://tokenbuddy.site"
export ANTHROPIC_AUTH_TOKEN="$TOKENBUDDY_API_KEY"
claude
```

## Remote MCP Endpoint (OAuth 2.0 Streamable HTTP)

- **Endpoint**: `https://tokenbuddy.site/api/agent/v1/mcp`
- **Registry ID**: `site.tokenbuddy/mcp` (active on Official MCP Registry)
- **Protected Resource Metadata**: `https://tokenbuddy.site/.well-known/oauth-protected-resource`
- **Capabilities**: Scoped live model pricing, usage & cost CSV exports, balance alert configuration, and white-label reseller read/plan operations.

## License

MIT — see [LICENSE](LICENSE).
