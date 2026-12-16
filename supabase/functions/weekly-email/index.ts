// Monday progress email for AccredReady.
//
// This function does NOT send email. It builds each hospital's Monday email
// and hands the list to a small Google Apps Script, which sends from Mk's
// Gmail (the same route as the welcome email) every Monday at 9 AM IST.
//
// verify_jwt is OFF: Apps Script has no Supabase session. Instead every
// POST must carry the header x-weekly-secret equal to WEEKLY_EMAIL_SECRET.
//
// POST {action:"list", test_to?:string, limit?:number}
//   -> {week_start, emails:[{to, subject, body, user_id, hospital_id, programme}]}
//   With test_to, every email goes to that address instead (limit 3 by default)
//   and the "already sent this week" check is skipped. Nothing is logged.
// POST {action:"sent", week_start, items:[{user_id, hospital_id, programme}]}
//   -> logs the sends in weekly_email_log so nobody gets two in one week.
// GET  ?u=<user_id>&s=<signature>
//   -> one-click unsubscribe (link at the bottom of every email).
//
// Secrets: WEEKLY_EMAIL_SECRET (shared with Apps Script),
//          EXCLUDE_EMAILS (comma list of own/test addresses that never get it).
// SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are provided by Supabase.

import { createClient } from "https://esm.sh/@supabase/supabase-js@2";
import { ELC_OES } from "./elc_oes.ts";

const IST = 330 * 60 * 1000;
const DAY = 24 * 60 * 60 * 1000;
const SITE = "https://accredready.in/?utm_source=monday_email&utm_medium=email";

const PROGRAMMES: Record<string, string> = {
  hco_full: "HCO Full Accreditation",
  shco_full: "SHCO Full Accreditation",
  eco_full: "ECO Full Accreditation",
  hco_elc: "HCO Entry Level Certification",
  shco_elc: "SHCO Entry Level Certification",
  dental_elc: "Dental Entry Level Certification",
};

type Item = { code: string; chapter: string; text: string; core: boolean };

const natural = (a: string, b: string) => String(a).localeCompare(String(b), undefined, { numeric: true, sensitivity: "base" });

function toMs(ts: string | null): number {
  if (!ts) return 0;
  const s = String(ts);
  const hasZone = /[zZ]$|[+-]\d\d:?\d\d$/.test(s);
  const ms = Date.parse(hasZone ? s : s.replace(" ", "T") + "Z");
  return Number.isFinite(ms) ? ms : 0;
}

// Same rules as src/components/WeeklyPlan.js, so the email and the dashboard show the same 10.
function weekStartMs(now = Date.now()): number {
  const ist = new Date(now + IST);
  const back = (ist.getUTCDay() + 6) % 7;
  return Date.UTC(ist.getUTCFullYear(), ist.getUTCMonth(), ist.getUTCDate() - back) - IST;
}
function daysUntil(dateStr: string | null, now = Date.now()): number | null {
  if (!dateStr) return null;
  const [y, m, d] = String(dateStr).slice(0, 10).split("-").map(Number);
  if (!y || !m || !d) return null;
  const ist = new Date(now + IST);
  const today = Date.UTC(ist.getUTCFullYear(), ist.getUTCMonth(), ist.getUTCDate());
  return Math.round((Date.UTC(y, m - 1, d) - today) / DAY);
}
function pickWeek(items: Item[], scoredAt: Record<string, number>, size = 10): Item[] {
  const pool = items.filter(i => !scoredAt[i.code]);
  const pick: Item[] = [];
  for (const core of [true, false]) {
    const byChapter: Record<string, Item[]> = {};
    pool.filter(i => i.core === core).sort((a, b) => natural(a.code, b.code)).forEach(i => {
      (byChapter[i.chapter] = byChapter[i.chapter] || []).push(i);
    });
    const chapters = Object.keys(byChapter).sort(natural);
    let added = true;
    while (pick.length < size && added) {
      added = false;
      for (const ch of chapters) {
        if (pick.length < size && byChapter[ch].length) { pick.push(byChapter[ch].shift()!); added = true; }
      }
    }
  }
  return pick;
}

async function hmac(text: string, secret: string): Promise<string> {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(text));
  return Array.from(new Uint8Array(sig)).map(b => b.toString(16).padStart(2, "0")).join("").slice(0, 32);
}

const json = (obj: unknown, status = 200) => new Response(JSON.stringify(obj), { status, headers: { "Content-Type": "application/json" } });

// Fetch every row of a query, 1000 at a time.
// deno-lint-ignore no-explicit-any
async function all(q: () => any): Promise<any[]> {
  const out: unknown[] = [];
  for (let from = 0; ; from += 1000) {
    const { data, error } = await q().range(from, from + 999);
    if (error) throw new Error(error.message);
    out.push(...(data || []));
    if (!data || data.length < 1000) break;
  }
  // deno-lint-ignore no-explicit-any
  return out as any[];
}

Deno.serve(async (req) => {
  const url = new URL(req.url);
  const secret = Deno.env.get("WEEKLY_EMAIL_SECRET") || "";
  const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);

  // ── One-click unsubscribe ──
  if (req.method === "GET") {
    const u = url.searchParams.get("u") || "";
    const s = url.searchParams.get("s") || "";
    const origin = req.headers.get("origin") || "";
    const cors: Record<string, string> = ["https://accredready.in", "https://www.accredready.in", "http://localhost:3000"].includes(origin)
      ? { "Access-Control-Allow-Origin": origin, "Vary": "Origin" } : {};
    const plain = (t: string, status = 200) => new Response(t, { status, headers: { "Content-Type": "text/plain; charset=utf-8", ...cors } });
    if (!secret || !u || s !== await hmac(u, secret)) return plain("This unsubscribe link is not valid. Please reply to the email and we will take you off the list.", 400);
    const { error } = await db.from("email_optouts").upsert({ user_id: u }, { onConflict: "user_id" });
    if (error) return plain("Something went wrong. Please reply to the email and we will take you off the list.", 500);
    return plain("Done. You will not get the AccredReady Monday email any more.\n\nYour account and data are unchanged.");
  }

  if (req.method !== "POST") return json({ error: "Method not allowed" }, 405);
  if (!secret || req.headers.get("x-weekly-secret") !== secret) return json({ error: "Unauthorized" }, 401);

  const body = await req.json().catch(() => ({}));
  const now = Date.now();
  const ws = weekStartMs(now);
  const weekStartDate = new Date(ws + IST).toISOString().slice(0, 10);

  // ── Log what Apps Script sent ──
  if (body.action === "sent") {
    const rows = (body.items || []).map((i: { user_id: string; hospital_id: string; programme?: string }) => ({
      user_id: i.user_id, hospital_id: i.hospital_id, programme: i.programme || null, week_start: body.week_start || weekStartDate,
    }));
    if (!rows.length) return json({ logged: 0 });
    const { error } = await db.from("weekly_email_log").upsert(rows, { onConflict: "user_id,week_start", ignoreDuplicates: true });
    if (error) return json({ error: error.message }, 500);
    return json({ logged: rows.length });
  }

  if (body.action !== "list") return json({ error: "Unknown action" }, 400);

  const testTo: string | null = body.test_to ? String(body.test_to) : null;
  const limit: number = Number(body.limit) || (testTo ? 3 : 1000);
  const exclude = new Set((Deno.env.get("EXCLUDE_EMAILS") || "").split(",").map(e => e.trim().toLowerCase()).filter(Boolean));

  try {
    // Who can get it: paid, permanent free, or trial still running. Not test/demo names.
    // Not signed up in the last 2 days (they just had the welcome email).
    const hospitals = (await all(() => db.from("hospitals").select("id, name, plan, access_until, created_at, last_programme")))
      .filter(h => {
        const active = h.plan === "paid" || h.plan === "free" || (h.access_until && toMs(h.access_until) > now);
        const isTest = /test|demo/i.test(h.name || "");
        const tooNew = toMs(h.created_at) > now - 2 * DAY;
        return active && !isTest && !tooNew;
      });
    const hospById: Record<string, any> = Object.fromEntries(hospitals.map(h => [h.id, h]));
    const ids = hospitals.map(h => h.id);
    if (!ids.length) return json({ week_start: weekStartDate, emails: [] });

    const profiles = (await all(() => db.from("profiles").select("id, hospital_id, name").in("hospital_id", ids)));
    const emails: Record<string, string> = {};
    for (let page = 1; ; page++) {
      const { data, error } = await db.auth.admin.listUsers({ page, perPage: 1000 });
      if (error) throw new Error(error.message);
      (data?.users || []).forEach(u => { if (u.email) emails[u.id] = u.email; });
      if (!data || data.users.length < 1000) break;
    }
    const optedOut = new Set((await all(() => db.from("email_optouts").select("user_id"))).map(r => r.user_id));
    const sentThisWeek = new Set((await all(() => db.from("weekly_email_log").select("user_id").eq("week_start", weekStartDate))).map(r => r.user_id));

    // Item lists, once.
    const [hcoOes, shcoOes, ecoOes, elcLevels] = await Promise.all([
      all(() => db.from("objective_elements").select("id, chapter_id, level, text")),
      all(() => db.from("shco_full_oes").select("oe_code, chapter, level, text")),
      all(() => db.from("eco_full_oes").select("oe_code, chapter, category, oe_text")),
      all(() => db.from("achieve_tips").select("oe_code, oe_level").eq("programme", "ELC")),
    ]);
    const elcLevel: Record<string, string> = Object.fromEntries(elcLevels.map(r => [r.oe_code, r.oe_level]));
    const ITEMS: Record<string, Item[]> = {
      hco_full: hcoOes.map(o => ({ code: o.id, chapter: o.chapter_id, text: o.text, core: o.level === "CORE" })),
      shco_full: shcoOes.map(o => ({ code: o.oe_code, chapter: o.chapter, text: o.text, core: o.level === "Core" })),
      eco_full: ecoOes.map(o => ({ code: o.oe_code, chapter: o.chapter, text: o.oe_text, core: String(o.category).toLowerCase() === "core" })),
      hco_elc: ELC_OES.map(o => ({ ...o, core: elcLevel[o.code] === "CORE" })),
    };
    ITEMS.shco_elc = ITEMS.hco_elc;

    // Scores: programme -> hospital -> {code: first-scored ms}
    const scored: Record<string, Record<string, Record<string, number>>> = {};
    const put = (p: string, h: string, code: string, ms: number) => {
      ((scored[p] = scored[p] || {})[h] = scored[p][h] || {})[code] = ms || 1;
    };
    const assessments = await all(() => db.from("assessments").select("id, hospital_id").in("hospital_id", ids));
    const hospOfAss: Record<string, string> = Object.fromEntries(assessments.map(a => [a.id, a.hospital_id]));
    const assIds = assessments.map(a => a.id);
    if (assIds.length) {
      (await all(() => db.from("scores").select("assessment_id, oe_id, score, updated_at").in("assessment_id", assIds)))
        .forEach(s => { if (s.score) put("hco_full", hospOfAss[s.assessment_id], s.oe_id, toMs(s.updated_at)); });
    }
    (await all(() => db.from("shco_full_scores").select("hospital_id, oe_code, score, scored_at").in("hospital_id", ids)))
      .forEach(s => { if (s.score) put("shco_full", s.hospital_id, s.oe_code, toMs(s.scored_at)); });
    (await all(() => db.from("eco_full_scores").select("hospital_id, oe_code, score, scored_at").in("hospital_id", ids)))
      .forEach(s => { if (s.score) put("eco_full", s.hospital_id, s.oe_code, toMs(s.scored_at)); });
    (await all(() => db.from("elc_scores").select("hospital_id, oe_code, status, programme, updated_at").in("hospital_id", ids)))
      .forEach(s => { if (s.status) put(s.programme === "SHCO_ELC" ? "shco_elc" : "hco_elc", s.hospital_id, s.oe_code, toMs(s.updated_at)); });

    const targets = await all(() => db.from("nabh_targets").select("hospital_id, programme, target_date").in("hospital_id", ids));
    const targetOf = (h: string, p: string) => targets.find(t => t.hospital_id === h && t.programme === p)?.target_date || null;

    const downloads = await all(() => db.from("document_downloads").select("hospital_id, programme, standard_code, document_type, downloaded_at").in("hospital_id", ids));

    const [hcoPolicies, shcoPolicies] = await Promise.all([
      all(() => db.from("hco_documents").select("standard_code, title, chapter").eq("document_type", "policy").not("storage_path", "is", null)),
      all(() => db.from("shco_policy_masters").select("standard_code, policy_title, chapter").not("master_docx_path", "is", null)),
    ]);
    const POLICIES: Record<string, { code: string; title: string }[]> = {
      hco_full: hcoPolicies.map(p => ({ code: p.standard_code, title: p.title })).sort((a, b) => natural(a.code, b.code)),
      shco_full: shcoPolicies.map(p => ({ code: p.standard_code, title: p.policy_title })).sort((a, b) => natural(a.code, b.code)),
    };

    const out = [];

    for (const p of profiles) {
      if (out.length >= limit) break;
      const email = emails[p.id];
      if (!email || exclude.has(email.toLowerCase()) || optedOut.has(p.id)) continue;
      if (!testTo && sentThisWeek.has(p.id)) continue;
      const h = hospById[p.hospital_id];
      if (!h) continue;

      // Programme: the one they used last, else the one with most scores.
      let prog: string | null = PROGRAMMES[h.last_programme] ? h.last_programme : null;
      if (!prog) {
        let best = 0;
        for (const k of Object.keys(scored)) {
          const n = Object.keys(scored[k][h.id] || {}).length;
          if (n > best) { best = n; prog = k; }
        }
      }

      const hospitalName = String(h.name || "your hospital").replace(/\s+(New|Trial|Active|Expired)$/i, "").trim();
      const lines: string[] = ["Hello, I am the founder of AccredReady.", ""];

      if (!prog) {
        lines.push(
          "You have an AccredReady account, but no programme is picked yet.",
          "",
          "Open your dashboard, pick your NABH programme, and score your first 10 items. It takes about 5 minutes and shows where your hospital stands.",
        );
      } else {
        const target = targetOf(h.id, prog);
        const days = daysUntil(target, now);
        lines.push(`Here is your week for ${PROGRAMMES[prog]}.`, "");
        if (days !== null && days > 0) lines.push(`${days} days left to your NABH assessment date.`);
        else if (!target) lines.push("Tip: add your target NABH date on your dashboard to see the days left and the pace you need.");

        const items = ITEMS[prog];
        if (items) {
          const sc = scored[prog]?.[h.id] || {};
          const lastWeek = Object.values(sc).filter(ms => ms >= ws - 7 * DAY && ms < ws).length;
          const total = items.length;
          const done = items.filter(i => sc[i.code]).length;
          if (lines[lines.length - 1] !== "") lines.push("");
          const soFar = `You've scored ${done} item${done === 1 ? "" : "s"} so far.`;
          lines.push(
            lastWeek > 0
              ? `Last week you scored ${lastWeek} item${lastWeek === 1 ? "" : "s"}. ${soFar}`
              : done > 0 ? `This week is a good one to start. ${soFar}` : "This week is a good one to start.",
          );
          if (days !== null && days > 0 && total - done > 0) {
            const perWeek = Math.ceil((total - done) / Math.max(1, Math.ceil(days / 7)));
            lines.push(`To finish in time, aim for about ${perWeek} a week.`);
          }
          const week = pickWeek(items, sc);
          if (week.length) {
            lines.push("", "Your next items to score:");
            week.slice(0, 3).forEach((i, n) => lines.push(`${n + 1}. ${i.code}: ${i.text}`));
            if (week.length > 3) lines.push(`and ${week.length - 3} more on your dashboard.`);
          }
        }

        const policies = POLICIES[prog];
        if (policies) {
          const isPaid = h.plan === "paid" || h.plan === "free";
          const dlProg = prog === "hco_full" ? "hco" : "shco";
          const got = new Set(downloads.filter(d => d.hospital_id === h.id && d.programme === dlProg && d.document_type === "policy").map(d => d.standard_code));
          const next = policies.find(x => (isPaid || x.code.startsWith("AAC.")) && !got.has(x.code));
          if (next) lines.push("", `Free this week: your ${next.title} policy (${next.code}), ready with your hospital name. Download it from your dashboard.`);
        }
      }

      const sig = await hmac(p.id, secret);
      lines.push(
        "",
        `Open your dashboard: ${SITE}`,
        "",
        "If any item is unclear, just reply to this email.",
        "",
        "Warm regards,",
        "Dr. Mehul Upadhyay",
        "AccredReady",
        "",
        "---",
        `Don't want these Monday emails? Unsubscribe: https://accredready.in/unsubscribe/?u=${p.id}&s=${sig}`,
      );

      out.push({
        to: testTo || email,
        subject: `Your NABH plan for this week, ${hospitalName}`,
        body: lines.join("\n"),
        user_id: p.id,
        hospital_id: h.id,
        programme: prog,
      });
    }

    return json({ week_start: weekStartDate, test: !!testTo, emails: out });
  } catch (e) {
    return json({ error: String((e as Error).message || e) }, 500);
  }
});
