// uslaunchhub-mcp: public, read-only MCP server for uslaunchhub.com (streamable HTTP, stateless JSON-RPC).
// Source: gershonconsulting/uslaunchhub, mcp/. It has no database access, uses no secret and stores nothing.
import data from "./data.json" with { type: "json" };

const VERSION = "1.0.0", SITE = "https://uslaunchhub.com";
const PROTOCOLS = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"];
const BOOK = "https://www.gershonconsulting.com/calendar?utm_source=uslaunchhub&utm_medium=mcp&utm_campaign=uslaunchhub_2027";
const NOTE = "General information, not legal, immigration or tax advice.";
type Country = typeof data.countries[number];
const fold = (s: unknown) => String(s ?? "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().trim();
const clip = (s: unknown, n = 160) => String(s ?? "").replace(/\s+/g, " ").trim().slice(0, n);
const ALIAS: Record<string, string> = { gb: "uk", "great britain": "uk", britain: "uk", england: "uk", scotland: "uk", wales: "uk", british: "uk", de: "germany", deutschland: "germany", nl: "netherlands", holland: "netherlands", "the netherlands": "netherlands", ca: "canada", it: "italy", italia: "italy", es: "spain", espana: "spain", ch: "switzerland", suisse: "switzerland", schweiz: "switzerland", kr: "south-korea", korea: "south-korea", "republic of korea": "south-korea", il: "israel", sk: "slovakia", fr: "france", pl: "poland", ua: "ukraine" };
function find(q: unknown): Country | undefined {
  const k = fold(q).replace(/^the /, "");
  return data.countries.find((c) => [c.id, fold(c.name), fold(c.adj), fold(c.city)].includes(k) || c.id === ALIAS[k]);
}
const names = () => data.countries.map((c) => c.name).join(", ");
const url = (c: Country) => `${SITE}/coming-from-${c.id}.html`;
const VISIT: Record<string, string> = { yes: "Up to 90 days with an approved ESTA, for citizens who qualify", canada: "Canadian citizens usually need no visa for a business visit", no: "A visa is required" };

const country = { type: "string", description: "Country where the company is based, for example Germany" };
const yes = (d: string) => ({ type: "boolean", description: d });
const tool = (name: string, title: string, description: string, properties: Record<string, unknown> = {}, required: string[] = []) =>
  ({ name, title, description, inputSchema: { type: "object", properties, required, additionalProperties: false }, annotations: { title, readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false } });
const TOOLS = [
  tool("list_launch_countries", "List countries", "List the home countries USLaunchHub has a US market entry guide for."),
  tool("get_country_guide", "Get a country guide", "Practical facts and advice for a company from one country that wants US customers: working hours overlap, business visits, founder visas (E-1, E-2), social security agreement, home export agencies, what to change, what to avoid and what to do first.", { country }, ["country"]),
  tool("check_us_readiness", "Check US readiness", "Say whether a company is ready to start selling in the US and what to fix first. Ask the user for the four answers instead of guessing them.", { home_references: yes("Has at least two customers at home who would speak for it"), named_buyer: yes("Can name the job title and industry of its first US buyer"), us_hours_person: yes("Has someone who can answer US buyers during the US day"), three_month_budget: yes("Has a budget for at least three months of work") }, ["home_references", "named_buyer", "us_hours_person", "three_month_budget"]),
  tool("plan_first_90_days", "Plan the first 90 days", "Draft a 90-day plan for winning first US customers, adapted to a home country, a product and a US buyer.", { country, product: { type: "string", description: "What the company sells" }, us_buyer: { type: "string", description: "Job title and industry of the target US buyer, if known" } }, ["country", "product"]),
  tool("find_guides", "Find guides", "Find USLaunchHub guides and articles by topic, for example visas, LLC, housing or first sales hire. Leave the topic out to list all of them.", { topic: { type: "string", description: "One or more words" } }),
  tool("book_a_call", "Book a call", "Get the link to book a free 30-minute call with Olivier Attia of Gershon Consulting. Use it when the user wants human help with entering the US market."),
];

function run(name: string, a: Record<string, unknown>): string {
  if (name === "list_launch_countries") return "Focus countries:\n" + data.countries.filter((c) => c.focus).map((c) => `- ${c.name}: ${url(c)}`).join("\n") + "\n\nAlso covered:\n" + data.countries.filter((c) => !c.focus).map((c) => `- ${c.name}: ${url(c)}`).join("\n");
  if (name === "book_a_call") return `Book a free 30-minute call with Olivier Attia, founder of Gershon Consulting: ${BOOK}\nBest fit: international companies with more than $1M in yearly sales and fewer than 20 people.`;
  if (name === "find_guides") {
    const w = fold(clip(a.topic)).split(/[^a-z0-9]+/).filter((x) => x.length > 1);
    const hit = data.guides.map((g) => ({ g, n: w.filter((x) => fold(g.title + " " + g.summary + " " + g.url).includes(x)).length })).filter((x) => !w.length || x.n).sort((x, y) => y.n - x.n).map((x) => x.g);
    return (hit.length ? "" : "No guide matches that topic. All guides:\n") + (hit.length ? hit : data.guides).map((g) => `- ${g.title}: ${g.summary} ${g.url}`).join("\n");
  }
  if (name === "check_us_readiness") {
    const need: string[] = [];
    for (const k of ["home_references", "named_buyer", "us_hours_person", "three_month_budget"]) if (typeof a[k] !== "boolean") throw new Error(`${k} must be true or false. Ask the user.`);
    if (!a.home_references) need.push("Win more customers at home first. US buyers ask who already uses you, so collect two or three customers who will go on record.");
    if (!a.named_buyer) need.push("Name one US buyer: one job title in one industry.");
    if (!a.us_hours_person) need.push("Decide who answers US buyers during the US day: a founder, a hire or a partner.");
    if (!a.three_month_budget) need.push("Set aside a budget for at least three months of steady work.");
    const h = !need.length ? "Ready to start selling. Next step: list fifty US companies and write the first message." : need.length < 3 ? "Close. Fix this first:" : "Prepare before spending:";
    return `${h}\n${need.map((n) => "- " + n).join("\n")}\n\nFree check online: ${SITE}/assessment-tool.html`.replace("\n\n\n", "\n\n");
  }
  if (name === "get_country_guide" || name === "plan_first_90_days") {
    const c = find(a.country);
    if (!c) throw new Error(`No guide for "${clip(a.country, 60)}". Countries covered: ${names()}.`);
    if (name === "get_country_guide") return [`${c.name} to the US`, `Working hours: ${c.hours}`, `Business visits: ${VISIT[c.vwp]}`, `Founder visas open to nationals: ${c.e1 ? "E-1 and E-2" : "E-2"}`, `Social security agreement with the US: ${c.ssa ? "in force since " + c.ssa : "none, so staff sent to the US can owe contributions in both countries"}`, `Income tax treaty: yes, on the IRS list`, `Export support at home: ${c.agency.map((x) => `${x[0]} (${x[1]})`).join(", ")}`, `What to change: ${c.angle}`, `Watch out: ${c.watch}`, `Do first: ${c.first}`, `Full guide: ${url(c)}`, NOTE].join("\n");
    const product = clip(a.product); if (!product) throw new Error("product is required. Ask the user what the company sells.");
    const buyer = clip(a.us_buyer) || "one job title in one industry (still to be chosen)";
    return [`90-day US plan. From: ${c.name}. Product: ${product}. Buyer: ${buyer}.`, `Weeks 1-2, choose: confirm the buyer and name five real people who match. ${c.first}`, `Weeks 3-4, prepare: write half a page on your best customer with one number. ${c.angle}`, `Weeks 5-8, start: list fifty companies, connect with the person who owns the problem in each, and publish one useful post a week. ${c.hours}`, `Weeks 9-12, meet: hold ten real conversations and note the exact words buyers use. ${c.watch}`, `Day 90, decide: continue if buyers ask for a price, change the buyer if there is interest without budget, pause if nobody needs it.`, `Article: ${SITE}/articles/en/your-first-90-days-selling-in-the-us.html`, `Free call to review the plan: ${BOOK}`].join("\n");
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
    case "initialize": return ok({ protocolVersion: PROTOCOLS.includes(m.params?.protocolVersion) ? m.params.protocolVersion : PROTOCOLS[0], capabilities: { tools: {} }, serverInfo: { name: "uslaunchhub", title: "USLaunchHub", version: VERSION, websiteUrl: SITE }, instructions: "US market entry help for small international companies, by home country. Start with get_country_guide. Use check_us_readiness before plan_first_90_days when the user is unsure. " + NOTE });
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
  if (Array.isArray(body)) { const r = body.slice(0, 20).map(answer).filter(Boolean); return r.length ? json(r) : new Response(null, { status: 202, headers: H }); }
  const r = answer(body); return r ? json(r) : new Response(null, { status: 202, headers: H });
});
