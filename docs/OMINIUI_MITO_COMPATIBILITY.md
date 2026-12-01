# OminiUI + MITO: Verified Integration Notes

Checked against the upstream OminiUI source and MITO's MCP documentation on 1 December 2026.

## OminiUI

Upstream: https://github.com/benjiyaya/OminiUI

OminiUI is a conversational interface that routes model tool calls to connected MCP servers. Its documented setup runs a Vite frontend and an Express backend. The backend must remain running while the UI is in use, and its MCP endpoints must be reachable.

The upstream MCP client uses StreamableHTTPClientTransport with the configured URL. Its ServerConfig contains name, displayName, url, enabled, and an optional idle timeout. The inspected MCP client/config code does not implement OAuth login or configurable auth headers.

## MITO MCP

Official endpoint: https://api.mito.ai/mcp

MITO's official instructions use OAuth sign-in. Browsing a workspace is free; generation spends workspace credits. MITO MCP can create images, video, music and sound effects and save media to the workspace. Its MCP interface does not build/edit the final timeline or create voiceovers.

Official setup guide: https://mito.ai/blog/mcp-ai-video/

## Compatibility result

A plain OminiUI server entry containing only the MITO URL is not a verified working connection. MITO requires OAuth, while the inspected upstream OminiUI MCP client does not currently implement that flow. Do not paste browser cookies or session tokens into configuration.

A real integration requires an MCP OAuth client flow (authorization redirect, callback, secure token storage and refresh), or an explicitly supported non-OAuth connection method from MITO. Until then, use MITO's own app or a supported MCP client.

## What GitHub can and cannot do

- GitHub stores NOVA code, prompts, manifests, renderer and workflows.
- GitHub Actions runs a short-lived FFmpeg job after real clips/audio are uploaded.
- GitHub Pages serves static frontend files only.
- GitHub Pages cannot host a persistent OminiUI Express backend or GPU model servers.
- A GitHub Actions runner is temporary, not a permanent interactive OminiUI server.

## No-spend rule

NOVA does not automatically invoke MITO, PixVerse, Runway, Higgsfield or another credit-based provider. Before generation, the owner must see the provider, model, expected cost/credits and approve the action.
