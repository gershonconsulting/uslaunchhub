// uslaunchhub-mcp 2.0: public, read-only MCP server for uslaunchhub.com (streamable HTTP, stateless JSON-RPC).
// A guide for people who want to move to the US. No database, no secret, nothing stored. Source: gershonconsulting/uslaunchhub, mcp/.
import { usRoutes } from "./routes.js";

type Place = { id: string; name: string; state: string; good: string; watch: string; work: string; pop: number; fb: number; rent: number; income: number; jobless: number; prices: number; top: string[] };
type Data = {
  checked: string; rules: string; us: { fb: number; rent: number; income: number; jobless: number }; places: Place[];
  routes: { id: string; name: string; short: string; gives: string; time: string; job: string; text: string }[];
  offices: { where: string; name: string; url: string; what: string; places: string[] }[];
  countries: { id: string; name: string; adj: string; treaty: string | null; ssa: string | null; visit: number; visa: string; surprise: string; leave: string; born: number; areas: [string, number][] }[];
  guides: { title: string; summary: string; url: string; text: string }[];
};
// The site data is generated with the pages, so merging to main updates the server too.
const DATA_URL = Deno.env.get("USLH_DATA_URL") ?? "https://raw.githubusercontent.com/gershonconsulting/uslaunchhub/main/mcp/data.json";
const HOUR = 3_600_000;
let data: Data;
let loaded = 0;
async function refresh() {
  if (Date.now() - loaded < HOUR) return;
  try {
    const res = await fetch(DATA_URL, { signal: AbortSignal.timeout(8000) });
    if (!res.ok) throw new Error(`data file returned ${res.status}`);
    const next = await res.json();
    if (!next?.places?.length || !next?.routes?.length) throw new Error("data file is incomplete");
    data = next;
    loaded = Date.now();
    NOTE = `Checked on ${data.checked}. General information, not legal advice. Rules change often: confirm on the official source and with an attorney or accredited representative.`;
  } catch (e) {
    if (!data) throw e; // keep the last good copy when there is one
    console.error("refresh failed, keeping the last copy:", e);
  }
}

const VERSION = "2.0.0", SITE = "https://uslaunchhub.com";
const PROTOCOLS = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"];
let NOTE = "";
const fold = (s: unknown) => String(s ?? "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().trim();
const clip = (s: unknown, n = 80) => String(s ?? "").replace(/\s+/g, " ").trim().slice(0, n);
const usd = (n: number) => "$" + n.toLocaleString("en-US");
const ALIAS: Record<string, string> = { gb: "uk", "great britain": "uk", britain: "uk", england: "uk", scotland: "uk", wales: "uk", deutschland: "germany", holland: "netherlands", italia: "italy", espana: "spain", suisse: "switzerland", schweiz: "switzerland", korea: "south-korea", "republic of korea": "south-korea" };
const country = (q: unknown) => { const k = fold(q).replace(/^the /, ""); return data.countries.find((c) => [c.id, fold(c.name), fold(c.adj)].includes(k) || c.id === ALIAS[k]); };
const place = (q: unknown) => { const k = fold(q); return k ? data.places.find((p) => p.id === k || fold(p.name) === k) ?? data.places.find((p) => fold(p.name).includes(k) || k.includes(fold(p.name).split(",")[0])) : undefined; };
const line = (p: Place) => `${p.name}, ${p.state}: rent ${usd(p.rent)}/month, prices ${p.prices} (US = 100), household income ${usd(p.income)}, unemployed ${p.jobless}%, born abroad ${p.fb}% | ${SITE}/places/${p.id}.html`;
const office = (o: Data["offices"][number]) => `- ${o.where}: ${o.name}. ${o.what} ${o.url}`;
const DATA = "Figures: US Census Bureau and Bureau of Economic Analysis, 2025, whole metropolitan areas.";

const en = (d: string, v: string[]) => ({ type: "string", description: d, enum: v });
const str = (description: string) => ({ type: "string", description });
const RANK: Record<string, [string, number]> = { lower_rent: ["rent", 1], lower_prices: ["prices", 1], higher_income: ["income", -1], low_unemployment: ["jobless", 1], more_people_born_abroad: ["fb", -1] };
const tool = (name: string, title: string, description: string, properties: Record<string, unknown> = {}, required: string[] = []) => ({ name, title, description, inputSchema: { type: "object", properties, required, additionalProperties: false }, annotations: { title, readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false } });
const ASK = {
  goal: en("What the person wants to do in the US", ["work", "business", "study", "retire", "unsure"]),
  country: str("Nationality, as a country name"),
  family: en("Family in the US. close = spouse, parent or child over 21 who is a citizen. greencard = spouse or parent with a green card. other = citizen brother or sister, or the person is the married or adult child of a citizen", ["close", "greencard", "other", "none"]),
  employer: en("offer = a US employer wants to hire them. transfer = their company has a US office", ["offer", "transfer", "none"]),
  degree: en("Has a university degree", ["yes", "no"]),
  recognized: en("Recognized in their field: awards, publications, press or a leading role", ["yes", "no"]),
  savings: en("Money to invest. low = under $50,000. mid = up to $937,500. high = more", ["low", "mid", "high"]),
};
const TOOLS = [
  tool("explore_options", "Explore ways to move to the US", "Give a short list of ways a person could move to the US. Ask the person for each answer instead of guessing.", ASK, Object.keys(ASK)),
  tool("get_visa_route", "Read about one route", "Full plain-English guide for one route to the US.", { route: en("The route", ["family", "work", "business", "invest", "talent", "study", "retire", "lottery", "protection"]) }, ["route"]),
  tool("compare_places", "Compare places to live", "Rank 30 US places by what matters most, with official 2025 figures.", { priority: en("What matters most", Object.keys(RANK)), max_rent: { type: "number", description: "Highest monthly rent in US dollars" } }, ["priority"]),
  tool("get_place", "Read about one place", "Figures, advice, work and local help for one US place.", { place: str("City, for example Chicago") }, ["place"]),
  tool("find_local_help", "Find local help", "State and city offices that help newcomers, plus national free help. Leave the place out to list all.", { place: str("US state or city") }),
  tool("get_country_guide", "Read a country guide", "For citizens of one country: options, where their community lives in the US, and what to do before leaving.", { country: str("Country of nationality") }, ["country"]),
  tool("what_changed_lately", "What changed lately", "Recent US immigration rule changes that affect people planning a move, with the date they were checked."),
  tool("find_guides", "Find everyday guides", "Find guides about everyday life in the US: housing, schools, health, jobs, credit, taxes, driving, English, moving. Returns the full text of the best match.", { topic: str("One or more words") }, ["topic"]),
];

function run(name: string, a: Record<string, unknown>): string {
  switch (name) {
    case "explore_options": {
      for (const [k, v] of Object.entries(ASK)) if (k !== "country" && !(v as { enum: string[] }).enum.includes(String(a[k]))) throw new Error(`${k} must be one of: ${(v as { enum: string[] }).enum.join(", ")}. Ask the person.`);
      const c = country(a.country), list = usRoutes({ ...a, country: c?.id ?? "other" }, c?.treaty ?? null) as { id: string; fit: string; why: string }[];
      return `Options to look at:\n${list.map((r) => `- ${data.routes.find((x) => x.id === r.id)!.name} (${r.fit.toLowerCase()}): ${r.why} ${SITE}/visa-${r.id}.html`).join("\n")}${c ? "" : "\nThis country has no guide here. Check whether it is on the State Department list of E-2 treaty countries, because that can open the business route."}\n\n${NOTE}`;
    }
    case "get_visa_route": {
      const r = data.routes.find((x) => x.id === a.route); if (!r) throw new Error(`route must be one of: ${data.routes.map((x) => x.id).join(", ")}`);
      return `${r.name}\nFor: ${r.short}\nYou get: ${r.gives}\nTime: ${r.time}\nJob offer: ${r.job}\n\n${r.text}\n\nPage: ${SITE}/visa-${r.id}.html\n${NOTE}`;
    }
    case "compare_places": {
      const k = RANK[String(a.priority)]; if (!k) throw new Error(`priority must be one of: ${Object.keys(RANK).join(", ")}`);
      const max = typeof a.max_rent === "number" && a.max_rent > 0 ? a.max_rent : Infinity;
      // deno-lint-ignore no-explicit-any
      const l = data.places.filter((p) => p.rent <= max).sort((x: any, y: any) => (x[k[0]] - y[k[0]]) * k[1]).slice(0, 10);
      if (!l.length) return `None of the 30 places has a typical rent of ${usd(max)} or less. The lowest is ${line([...data.places].sort((x, y) => x.rent - y.rent)[0])}`;
      return `${l.map((p, i) => `${i + 1}. ${line(p)}`).join("\n")}\n\nUS: rent ${usd(data.us.rent)}, income ${usd(data.us.income)}, unemployed ${data.us.jobless}%, born abroad ${data.us.fb}%.\n${DATA}\nAll 30: ${SITE}/places.html`;
    }
    case "get_place": {
      const p = place(clip(a.place)); if (!p) throw new Error(`No page for that place. Places covered: ${data.places.map((x) => x.name).join("; ")}.`);
      const h = data.offices.filter((o) => (o.places as string[]).includes(p.id));
      return `${line(p)}\nGood choice if: ${p.good}\nThink twice about: ${p.watch}\nWork: ${p.work}\nLargest groups born abroad: ${p.top.join(", ")}\nLocal help:\n${h.length ? h.map(office).join("\n") : "- No newcomer office confirmed. Try the public library and dial 211."}\n${DATA}`;
    }
    case "find_local_help": {
      const k = fold(clip(a.place)), p = place(k), l = k ? data.offices.filter((o) => fold(o.where).includes(k) || k.includes(fold(o.where)) || (p && (o.places as string[]).includes(p.id))) : data.offices;
      return `${l.length ? l.map(office).join("\n") : "No state or city office confirmed there yet."}\n\nAnywhere in the US:\n- Dial 211 for local services (most of the country)\n- Nonprofit immigration legal help: https://www.immigrationadvocates.org/nonprofit/legaldirectory/\n- Accredited organizations: https://www.justice.gov/eoir/recognition-accreditation-roster-reports\n- Community health centers: https://findahealthcenter.hrsa.gov\nThese offices do not give visas and never charge for one. Ask a legal service before using cash benefits, because it can affect a green card case.\nPage: ${SITE}/local-help.html`;
    }
    case "get_country_guide": {
      const c = country(clip(a.country)); if (!c) throw new Error(`No guide for that country yet. Countries covered: ${data.countries.map((x) => x.name).join(", ")}.`);
      return `Moving to the US from ${c.name}\nOptions: ${c.visa}\nTreaty visas: ${c.treaty ?? "none"}\nShort visits: ${["visitor visa needed", "up to 90 days with an ESTA", "usually up to six months without a visa"][c.visit]}\nSocial security agreement: ${c.ssa ? "since " + c.ssa : "none"}\nWhere the community lives (Census 2020-2024): ${c.areas.map((x) => `${x[0]} ${x[1].toLocaleString("en-US")}`).join("; ")}\nWhat surprises people: ${c.surprise}\nBefore leaving: ${c.leave}\nPage: ${SITE}/coming-from-${c.id}.html\n${NOTE}`;
    }
    case "what_changed_lately": return `${data.rules}\n\nPage: ${SITE}/rules-now.html\n${NOTE}`;
    case "find_guides": {
      const w = fold(clip(a.topic, 160)).split(/[^a-z0-9]+/).filter((x) => x.length > 2);
      const hit = data.guides.map((g) => ({ g, n: w.reduce((s, x) => s + (fold(g.title).includes(x) ? 5 : 0) + (fold(g.summary).includes(x) ? 2 : 0) + (fold(g.text).includes(x) ? 1 : 0), 0) })).filter((x) => x.n).sort((x, y) => y.n - x.n);
      if (!hit.length) return `No guide matches. All guides:\n${data.guides.map((g) => `- ${g.title}: ${g.url}`).join("\n")}`;
      return `${hit[0].g.title}\n${hit[0].g.text || hit[0].g.summary}\nPage: ${hit[0].g.url}\n\nRelated:\n${hit.slice(1, 4).map((x) => `- ${x.g.title}: ${x.g.url}`).join("\n") || "- none"}`;
    }
  }
  throw new RangeError("Unknown tool");
}

const H = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Methods": "POST, GET, OPTIONS", "Access-Control-Allow-Headers": "content-type, accept, authorization, mcp-protocol-version, mcp-session-id" };
const json = (o: unknown, status = 200) => new Response(JSON.stringify(o), { status, headers: { ...H, "Content-Type": "application/json" } });
// deno-lint-ignore no-explicit-any
function answer(m: any) {
  const id = m?.id ?? null, ok = (result: unknown) => ({ jsonrpc: "2.0", id, result }), bad = (code: number, message: string) => ({ jsonrpc: "2.0", id, error: { code, message } });
  if (!m || m.jsonrpc !== "2.0" || typeof m.method !== "string") return bad(-32600, "Invalid request");
  if (m.id === undefined) return null;
  switch (m.method) {
    case "initialize": return ok({ protocolVersion: PROTOCOLS.includes(m.params?.protocolVersion) ? m.params.protocolVersion : PROTOCOLS[0], capabilities: { tools: {} }, serverInfo: { name: "uslaunchhub", title: "USLaunchHub", version: VERSION, websiteUrl: SITE }, instructions: "Help for people who want to move to the United States: options, places to live, local help and everyday life. Start with explore_options when someone asks if or how they could move. Check what_changed_lately before stating a rule. If someone is in danger or has an asylum case, send them to free legal help first. " + NOTE });
    case "ping": return ok({});
    case "tools/list": return ok({ tools: TOOLS });
    case "tools/call":
      try { return ok({ content: [{ type: "text", text: run(m.params?.name, m.params?.arguments ?? {}) }] }); }
      catch (e) { return e instanceof RangeError ? bad(-32602, e.message) : ok({ content: [{ type: "text", text: (e as Error).message }], isError: true }); }
    default: return bad(-32601, "Method not found");
  }
}
Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: H });
  if (req.method !== "POST") return new Response("USLaunchHub MCP server. How to connect: " + SITE + "/mcp.html", { status: 405, headers: { ...H, Allow: "POST, OPTIONS" } });
  const raw = await req.text(); if (raw.length > 50000) return json({ jsonrpc: "2.0", id: null, error: { code: -32600, message: "Request too large" } }, 413);
  let body; try { body = JSON.parse(raw); } catch { return json({ jsonrpc: "2.0", id: null, error: { code: -32700, message: "Parse error" } }, 400); }
  try { await refresh(); } catch (e) {
    console.error(e);
    return json({ jsonrpc: "2.0", id: body?.id ?? null, error: { code: -32603, message: "The site data could not be loaded. Try again in a minute, or read the pages at " + SITE } }, 503);
  }
  if (Array.isArray(body)) { const r = body.slice(0, 20).map(answer).filter(Boolean); return r.length ? json(r) : new Response(null, { status: 202, headers: H }); }
  const r = answer(body); return r ? json(r) : new Response(null, { status: 202, headers: H });
});
