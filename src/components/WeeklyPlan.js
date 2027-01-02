// "Your NABH plan" card on each programme dashboard.
// 1. Asks for the hospital's target NABH assessment date (optional, "Not sure yet" hides it for 7 days).
// 2. Shows days left and the pace needed to score every item by that date.
// 3. Shows the next 10 items not scored yet, Core items first, spread across chapters.
//    When one is scored, the next one takes its place. A progress line counts items scored
//    this week (Monday to Sunday, India time) against the weekly pace. Nothing extra is stored.
// The target date lives in nabh_targets (one row per hospital per programme).
// Dental ELC has checklists instead of scored items, so it gets the countdown only.
import React, { useEffect, useMemo, useState } from "react";
import { supabase } from "../supabaseClient";

const IST_OFFSET_MS = 330 * 60 * 1000;
const DAY_MS = 24 * 60 * 60 * 1000;

const CHAPTER_NAMES = {
  AAC: "Access, Assessment and Continuity of Care",
  COP: "Care of Patients",
  MOM: "Management of Medication",
  PRE: "Patient Rights and Education",
  IPC: "Infection Prevention and Control",
  HIC: "Hospital Infection Control",
  PSQ: "Patient Safety and Quality Improvement",
  ROM: "Responsibilities of Management",
  FMS: "Facility Management and Safety",
  HRM: "Human Resource Management",
  IMS: "Information Management System",
};

const natural = (a, b) => String(a).localeCompare(String(b), undefined, { numeric: true, sensitivity: "base" });

// Timestamps without a zone come back without "Z"; they are stored in UTC.
function toMs(ts) {
  if (!ts) return 0;
  const s = String(ts);
  const hasZone = /[zZ]$|[+-]\d\d:?\d\d$/.test(s);
  const ms = Date.parse(hasZone ? s : s.replace(" ", "T") + "Z");
  return Number.isFinite(ms) ? ms : 0;
}

// Monday 00:00 India time, as a UTC millisecond value.
export function weekStartMs(now = Date.now()) {
  const ist = new Date(now + IST_OFFSET_MS);
  const back = (ist.getUTCDay() + 6) % 7;
  return Date.UTC(ist.getUTCFullYear(), ist.getUTCMonth(), ist.getUTCDate() - back) - IST_OFFSET_MS;
}

// Whole days from today (India time) to the target date (YYYY-MM-DD).
export function daysUntil(dateStr, now = Date.now()) {
  if (!dateStr) return null;
  const [y, m, d] = String(dateStr).slice(0, 10).split("-").map(Number);
  if (!y || !m || !d) return null;
  const ist = new Date(now + IST_OFFSET_MS);
  const today = Date.UTC(ist.getUTCFullYear(), ist.getUTCMonth(), ist.getUTCDate());
  return Math.round((Date.UTC(y, m - 1, d) - today) / DAY_MS);
}

// items: [{code, chapter, text, core}], scoredAt: {code: ms}
// Pool = items not scored yet. Core first, then one per chapter in turn.
export function pickWeek(items, scoredAt, size = 10) {
  const pool = items.filter(i => !scoredAt[i.code]);
  const pick = [];
  [true, false].forEach(core => {
    const byChapter = {};
    pool.filter(i => !!i.core === core).sort((a, b) => natural(a.code, b.code)).forEach(i => {
      (byChapter[i.chapter] = byChapter[i.chapter] || []).push(i);
    });
    const chapters = Object.keys(byChapter).sort(natural);
    let added = true;
    while (pick.length < size && added) {
      added = false;
      for (const ch of chapters) {
        if (pick.length < size && byChapter[ch].length) { pick.push(byChapter[ch].shift()); added = true; }
      }
    }
  });
  return pick;
}

// Loads every item of a programme plus when each one was first scored.
async function loadItems(programme, hospitalId, assessmentId, elcOeList) {
  if (programme === "hco_full") {
    const [{ data: oes }, { data: sc }] = await Promise.all([
      supabase.from("objective_elements").select("id, chapter_id, level, text"),
      supabase.from("scores").select("oe_id, score, updated_at").eq("assessment_id", assessmentId),
    ]);
    const scoredAt = {};
    (sc || []).forEach(s => { if (s.score) scoredAt[s.oe_id] = toMs(s.updated_at) || 1; });
    return { items: (oes || []).map(o => ({ code: o.id, chapter: o.chapter_id, text: o.text, core: o.level === "CORE" })), scoredAt };
  }
  if (programme === "shco_full") {
    const [{ data: oes }, { data: sc }] = await Promise.all([
      supabase.from("shco_full_oes").select("oe_code, chapter, level, text"),
      supabase.from("shco_full_scores").select("oe_code, score, scored_at").eq("hospital_id", hospitalId),
    ]);
    const scoredAt = {};
    (sc || []).forEach(s => { if (s.score) scoredAt[s.oe_code] = toMs(s.scored_at) || 1; });
    return { items: (oes || []).map(o => ({ code: o.oe_code, chapter: o.chapter, text: o.text, core: o.level === "Core" })), scoredAt };
  }
  if (programme === "eco_full") {
    const [{ data: oes }, { data: sc }] = await Promise.all([
      supabase.from("eco_full_oes").select("oe_code, chapter, category, oe_text"),
      supabase.from("eco_full_scores").select("oe_code, score, scored_at").eq("hospital_id", hospitalId),
    ]);
    const scoredAt = {};
    (sc || []).forEach(s => { if (s.score) scoredAt[s.oe_code] = toMs(s.scored_at) || 1; });
    return { items: (oes || []).map(o => ({ code: o.oe_code, chapter: o.chapter, text: o.oe_text, core: String(o.category).toLowerCase() === "core" })), scoredAt };
  }
  if (programme === "hco_elc" || programme === "shco_elc") {
    const [{ data: lv }, { data: sc }] = await Promise.all([
      supabase.from("achieve_tips").select("oe_code, oe_level").eq("programme", "ELC"),
      supabase.from("elc_scores").select("oe_code, status, updated_at")
        .eq("hospital_id", hospitalId).eq("programme", programme === "hco_elc" ? "HCO_ELC" : "SHCO_ELC"),
    ]);
    const level = {};
    (lv || []).forEach(r => { level[r.oe_code] = r.oe_level; });
    const scoredAt = {};
    (sc || []).forEach(s => { if (s.status) scoredAt[s.oe_code] = toMs(s.updated_at) || 1; });
    return { items: (elcOeList || []).map(o => ({ code: o.code, chapter: o.chapter, text: o.text, core: level[o.code] === "CORE" })), scoredAt };
  }
  return { items: [], scoredAt: {} };
}

const snoozeKey = (p, h) => `ar_target_snooze_${p}_${h}`;
// Same keys FirstTen writes. HCO Full moved to "Your first 20" with its own key (Dec 29 2026).
const firstTenClosedKey = (p, h) => p === "hco" ? `ar_first20_closed_hco_${h}` : `ar_first10_closed_${p}_${h}`;
const readLS = k => { try { return localStorage.getItem(k); } catch (_) { return null; } };
const writeLS = (k, v) => { try { localStorage.setItem(k, v); } catch (_) {} };

export default function WeeklyPlan({ programme, hospitalId, assessmentId, userId, T, elcOeList, onOpenScoring, refreshKey }) {
  const [target, setTarget] = useState(undefined); // undefined = loading, null = none
  const [editing, setEditing] = useState(false);
  const [dateInput, setDateInput] = useState("");
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");
  const [data, setData] = useState(null);
  const [snoozed, setSnoozed] = useState(() => Number(readLS(snoozeKey(programme, hospitalId)) || 0) > Date.now());

  const countdownOnly = programme === "dental_elc";

  useEffect(() => {
    if (!hospitalId) return;
    let cancelled = false;
    supabase.from("nabh_targets").select("target_date").eq("hospital_id", hospitalId).eq("programme", programme).maybeSingle()
      .then(({ data: row, error: err }) => {
        if (cancelled) return;
        if (err) { console.warn("Target date load failed:", err.message); setTarget(null); return; }
        setTarget(row?.target_date || null);
      });
    return () => { cancelled = true; };
  }, [programme, hospitalId]);

  useEffect(() => {
    if (countdownOnly || !hospitalId || (programme === "hco_full" && !assessmentId)) return;
    let cancelled = false;
    loadItems(programme, hospitalId, assessmentId, elcOeList)
      .then(d => { if (!cancelled) setData(d); })
      .catch(e => { console.error("Weekly plan load failed:", e); if (!cancelled) setData({ items: [], scoredAt: {} }); });
    return () => { cancelled = true; };
  }, [programme, hospitalId, assessmentId, elcOeList, countdownOnly, refreshKey]);

  const weekStart = weekStartMs();
  const week = useMemo(() => (data ? pickWeek(data.items, data.scoredAt) : []), [data]);

  if (!hospitalId || target === undefined) return null;

  const saveDate = async () => {
    setError("");
    const days = daysUntil(dateInput);
    if (days === null) { setError("Please pick a date."); return; }
    if (days < 0) { setError("Please pick a date in the future."); return; }
    setSaving(true);
    const { error: err } = await supabase.from("nabh_targets").upsert(
      { hospital_id: hospitalId, programme, target_date: dateInput, updated_by: userId || null, updated_at: new Date().toISOString() },
      { onConflict: "hospital_id,programme" });
    setSaving(false);
    if (err) { setError("Could not save the date. Please try again."); console.warn(err.message); return; }
    setTarget(dateInput);
    setEditing(false);
  };

  const notSure = () => {
    writeLS(snoozeKey(programme, hospitalId), String(Date.now() + 7 * DAY_MS));
    setSnoozed(true);
    setEditing(false);
  };

  const box = { background: T.panel, border: `1px solid ${T.border}`, borderRadius: 12, padding: "16px 18px", marginBottom: 14 };
  const label = { fontSize: 11, fontWeight: 800, letterSpacing: 1.5, color: T.green, marginBottom: 6 };
  const btn = { padding: "9px 16px", borderRadius: 8, border: "none", background: T.green, color: T.panel, fontSize: 13.5, fontWeight: 800, cursor: "pointer" };
  const quiet = { padding: "9px 14px", borderRadius: 8, border: `1px solid ${T.border}`, background: "transparent", color: T.muted, fontSize: 13, cursor: "pointer" };
  const linkBtn = { background: "none", border: "none", padding: 0, color: T.green, fontSize: 12.5, fontWeight: 700, cursor: "pointer", textDecoration: "underline" };

  const askCard = (
    <div style={box}>
      <div style={label}>YOUR NABH DATE</div>
      <div style={{ fontSize: 15, fontWeight: 700, color: T.text, marginBottom: 4, lineHeight: 1.5 }}>
        When do you want your NABH assessment?
      </div>
      <div style={{ fontSize: 12.5, color: T.muted, marginBottom: 12 }}>
        We'll show the days left and how much to do each week. You can change it any time.
      </div>
      <div style={{ display: "flex", gap: 8, flexWrap: "wrap", alignItems: "center" }}>
        <input type="date" value={dateInput} onChange={e => setDateInput(e.target.value)} aria-label="Target NABH assessment date"
          style={{ padding: "8px 10px", borderRadius: 8, border: `1px solid ${T.border}`, background: T.panel2, color: T.text, fontSize: 14 }} />
        <button style={btn} disabled={saving} onClick={saveDate}>{saving ? "Saving…" : "Save date"}</button>
        {target ? <button style={quiet} onClick={() => { setEditing(false); setError(""); }}>Cancel</button>
                : <button style={quiet} onClick={notSure}>Not sure yet</button>}
      </div>
      {error && <div role="alert" style={{ fontSize: 12.5, color: T.red, marginTop: 8 }}>{error}</div>}
    </div>
  );

  if (editing || (!target && !snoozed)) return askCard;

  const days = daysUntil(target);
  const total = data ? data.items.length : 0;
  const scoredTotal = data ? data.items.filter(i => data.scoredAt[i.code]).length : 0;
  const left = total - scoredTotal;
  const weeksLeft = days !== null && days > 0 ? Math.max(1, Math.ceil(days / 7)) : 0;
  const perWeek = weeksLeft ? Math.ceil(left / weeksLeft) : 0;
  const doneThisWeek = data ? data.items.filter(i => data.scoredAt[i.code] && data.scoredAt[i.code] >= weekStart).length : 0;
  // Weekly goal: the pace to finish by the date, or 10 when no date is set.
  const weekGoal = perWeek > 0 ? perWeek : 10;
  const weekGoalMet = doneThisWeek >= weekGoal;
  const dateText = target ? new Date(`${target}T00:00:00Z`).toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" }) : "";

  // New users see the "Your first 10" box; don't show a second list of 10 next to it.
  // Entry Level keeps its own key per programme (shco_elc, hco_elc), the same one FirstTen uses.
  const firstTenKey = programme === "hco_full" ? "hco" : programme === "shco_full" ? "shco" : programme;
  const firstTenShowing = ["hco_full", "shco_full", "shco_elc", "hco_elc"].includes(programme)
    && scoredTotal < 10 && readLS(firstTenClosedKey(firstTenKey, hospitalId)) !== "1";
  const showWeek = !countdownOnly && data && week.length > 0 && !firstTenShowing;

  let countdownLine = null;
  if (target && days !== null) {
    if (days > 0) countdownLine = <><b style={{ color: T.green, fontSize: 22 }}>{days}</b> day{days === 1 ? "" : "s"} left to your NABH date ({dateText})</>;
    else if (days === 0) countdownLine = <>Your NABH date is today ({dateText}). All the best!</>;
    else countdownLine = <>Your NABH date ({dateText}) has passed. Set a new one?</>;
  }

  let paceLine = null;
  if (target && data && !countdownOnly && days > 0) {
    paceLine = left === 0
      ? "Every item is scored. Keep your evidence up to date."
      : `${left} item${left === 1 ? "" : "s"} left to score. That's about ${perWeek} a week to finish in time.`;
  }

  if (countdownOnly && !target) {
    return (
      <div style={{ ...box, padding: "10px 16px" }}>
        <button style={linkBtn} onClick={() => setEditing(true)}>Add your NABH assessment date</button>
      </div>
    );
  }
  if (!countdownLine && !showWeek) return null;

  return (
    <div style={box}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", gap: 10, marginBottom: 6 }}>
        <div style={label}>YOUR NABH PLAN</div>
        {target
          ? <button style={linkBtn} onClick={() => { setDateInput(target); setEditing(true); }}>Change date</button>
          : <button style={linkBtn} onClick={() => setEditing(true)}>Add your NABH date</button>}
      </div>
      {countdownLine && <div style={{ fontSize: 15, fontWeight: 700, color: T.text, lineHeight: 1.5 }}>{countdownLine}</div>}
      {paceLine && <div style={{ fontSize: 13, color: T.muted, marginTop: 4 }}>{paceLine}</div>}

      {showWeek && (
        <div style={{ marginTop: countdownLine ? 14 : 0 }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", gap: 10, marginBottom: 6 }}>
            <div style={{ fontSize: 14, fontWeight: 800, color: T.text }}>Your next {week.length} to score</div>
            <div style={{ fontSize: 12, fontWeight: 700, color: weekGoalMet ? T.green : T.muted }}>This week: {doneThisWeek} of {weekGoal} done</div>
          </div>
          <div style={{ height: 6, borderRadius: 6, background: T.panel2, marginBottom: 10, overflow: "hidden" }}>
            <div style={{ height: "100%", width: `${Math.min(100, (doneThisWeek / weekGoal) * 100)}%`, background: T.green, transition: "width .2s" }} />
          </div>
          {weekGoalMet && (
            <div style={{ fontSize: 12.5, color: T.green, fontWeight: 700, marginBottom: 6 }}>
              You've done this week's {weekGoal}. Anything more puts you ahead.
            </div>
          )}
          {week.map((it, idx) => {
            return (
              <div key={it.code} style={{ display: "flex", gap: 10, padding: "8px 0", borderTop: idx ? `1px solid ${T.border}` : "none" }}>
                <div aria-hidden="true" style={{ width: 18, flexShrink: 0, color: T.muted, fontWeight: 800 }}>○</div>
                <div style={{ minWidth: 0 }}>
                  <div style={{ fontSize: 11, color: T.muted, fontWeight: 700, marginBottom: 2 }}>
                    {CHAPTER_NAMES[it.chapter] || it.chapter} · {it.code}{it.core ? " · Core" : ""}
                  </div>
                  <div style={{ fontSize: 13, color: T.text, lineHeight: 1.45 }}>{it.text}</div>
                </div>
              </div>
            );
          })}
          {onOpenScoring && (
            <button style={{ ...btn, marginTop: 10 }} onClick={onOpenScoring}>Score these items →</button>
          )}
        </div>
      )}
    </div>
  );
}
