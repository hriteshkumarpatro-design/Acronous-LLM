/** Minimal zero-dependency client for the self-hosted Acronous brain. */

export const DEFAULT_BRAIN_URL = "http://127.0.0.1:8000";
export const DEFAULT_API_URL = "https://api.acronous.com";

async function request(url, { method = "GET", body, headers = {} } = {}) {
  const resp = await fetch(url, {
    method,
    headers: { "Content-Type": "application/json", ...headers },
    body: body ? JSON.stringify(body) : undefined,
  });
  if (!resp.ok) {
    throw new Error(`Acronous HTTP ${resp.status}: ${await resp.text()}`);
  }
  return resp.json();
}

/** Get the auto-selected model map (requires private-brain internal key). */
export async function activeModels({ baseUrl = DEFAULT_BRAIN_URL, internalKey = "" } = {}) {
  return request(`${baseUrl.replace(/\/$/, "")}/v1/models/active`, {
    headers: internalKey ? { "X-Acronous-Internal-Key": internalKey } : {},
  });
}

/** Chat through the public Acronous gateway with an API key (ak_...). */
export async function chat(message, { apiKey, apiUrl = DEFAULT_API_URL, model } = {}) {
  if (!apiKey) throw new Error("apiKey (ak_...) is required");
  return request(`${apiUrl.replace(/\/$/, "")}/v1/chat`, {
    method: "POST",
    headers: { Authorization: `Bearer ${apiKey}` },
    body: { message, ...(model ? { model } : {}) },
  });
}

/** MCP JSON-RPC 2.0 call through the public gateway. */
export async function mcp(method, params = {}, { apiKey, apiUrl = DEFAULT_API_URL } = {}) {
  if (!apiKey) throw new Error("apiKey (ak_...) is required");
  return request(`${apiUrl.replace(/\/$/, "")}/v1/mcp`, {
    method: "POST",
    headers: { Authorization: `Bearer ${apiKey}` },
    body: { jsonrpc: "2.0", id: 1, method, params },
  });
}

export default { activeModels, chat, mcp, DEFAULT_BRAIN_URL, DEFAULT_API_URL };
