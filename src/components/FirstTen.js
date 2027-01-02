// Starter card for new users on the HCO Full and SHCO Full dashboards.
// HCO Full: "Your first 20", a fixed list Mk picked (Dec 29 2026), in two parts of 10.
//   Part 1 is the old first 10 (one Core item per chapter), so earlier scores still count.
//   Part 2 is 10 patient safety Core items an assessor checks first on a round.
//   Hidden once the hospital has 10 or more scores outside these 20, or after Hide this.
//   The result card stays when Score the full list or Fix gaps is pressed.
// SHCO Full: "Your first 10", one Core item from each chapter, as before.
// SHCO and HCO Entry Level: "Your first 10", a fixed list Mk picked (Jan 2 2027), one per
//   chapter, the same 10 for both. Marked Met / Partial / Not Met like the Score OEs screen,
//   and saved through that programme's own save function (onSaveElc), so both stay in step.
// Items are scored right here on the dashboard, then a short result card shows.
import React, { useEffect, useState } from "react";
import { supabase } from "../supabaseClient";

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

// Each programme keeps its own score labels, the same ones used on its Score OEs screen.
const LABELS = {
  hco: ["", "None", "Partial", "Mostly", "Full", "Excellent"],
  shco: ["", "No", "Poor", "Partial", "Good", "Full"],
};

// HCO Full first 20, in Mk's order. Rows 1-10 = the old first 10, rows 11-20 = safety items.
export const HCO_FIRST_20 = [
  "AAC.2.b", "COP.1.b", "FMS.1.a", "HRM.1.b", "IMS.1.a",
  "IPC.1.a", "MOM.2.a", "PRE.1.c", "PSQ.1.a", "ROM.1.a",
  "COP.14.d", "COP.16.b", "IPC.3.b", "IPC.4.d", "MOM.3.e",
  "MOM.3.g", "HRM.5.e", "HRM.11.d", "PRE.4.a", "FMS.7.a",
];
const PART = 10;

// Entry Level first 10 (SHCO and HCO), in Mk's order. Codes as in HCO_ELC_OE_LIST.
export const ELC_FIRST_10 = [
  "AAC2b", "COP2c", "MOM2c", "PRE1a", "IPC1b",
  "PSQ1b", "ROM1b", "FMS4a", "HRM5b", "IMS2c",
];
const ELC_PROGRAMMES = { shco_elc: "SHCO_ELC", hco_elc: "HCO_ELC" };
// Same labels and order as the Entry Level Score OEs screen.
const ELC_BUTTONS = [
  { v: "met", label: "✓ Met" },
  { v: "partial", label: "~ Partial" },
  { v: "not_met", label: "✗ Not Met" },
];
const ELC_RANK = { not_met: 1, partial: 2, met: 3 };

// Which group a score falls in: "in" place, "part"ly, or "not" yet.
// Full programmes score 1-5; Entry Level marks met / partial / not_met.
function bucket(v) {
  if (!v) return null;
  if (v === "met") return "in";
  if (v === "partial") return "part";
  if (v === "not_met") return "not";
  return v >= 4 ? "in" : v >= 2 ? "part" : "not";
}

// Puts the Entry Level rows in the order of ELC_FIRST_10, dropping any code not found.
export function orderElcTen(list) {
  const byCode = {};
  (list || []).forEach(o => { byCode[o.code] = o; });
  return ELC_FIRST_10.map(c => byCode[c]).filter(Boolean)
    .map(o => ({ code: o.code, chapter: o.chapter, text: o.text }));
}

const natural = (a, b) => a.localeCompare(b, undefined, { numeric: true, sensitivity: "base" });
// HCO uses a new key, so someone who closed the old first 10 sees part 2 once.
const doneKey = (programme, hospitalId) => programme === "hco"
  ? `ar_first20_closed_hco_${hospitalId}`
  : `ar_first10_closed_${programme}_${hospitalId}`;
// Score button colours. Not picked: the button's own colour for text and a solid border,
// on a light tint, so it is easy to see on the dark screen. Picked: filled, white text.
const scoreBtnColors = (on, c) => on
  ? { background: c, border: `1px solid ${c}`, color: "#fff" }
  : { background: `${c}1f`, border: `1px solid ${c}`, color: c };
const track = (name) => { try { if (window.gtag) window.gtag("event", name); } catch (_) {} };

// Puts the HCO rows in the order of HCO_FIRST_20, dropping any code not found.
export function orderHcoTwenty(rows) {
  const byCode = {};
  rows.forEach(r => { byCode[r.code] = r; });
  return HCO_FIRST_20.map(c => byCode[c]).filter(Boolean);
}

// Should the HCO card stay hidden when the dashboard opens? Yes once 10+ items are
// scored outside the 20: they are already working through the full list.
export function hcoHidden(listCodes, scoreMap) {
  const inList = new Set(listCodes);
  const outside = Object.keys(scoreMap).filter(c => scoreMap[c] && !inList.has(c)).length;
  return outside >= 10;
}

function isClosed(programme, hospitalId) {
  try { return localStorage.getItem(doneKey(programme, hospitalId)) === "1"; } catch (_) { return false; }
}

// Picks the first Core item (in natural code order) from each chapter.
function pickTen(rows) {
  const byChapter = {};
  rows.slice().sort((a, b) => natural(a.code, b.code)).forEach(r => {
    if (!byChapter[r.chapter]) byChapter[r.chapter] = r;
  });
  return Object.values(byChapter).sort((a, b) => natural(a.chapter, b.chapter)).slice(0, 10);
}

export default function FirstTen({ programme, hospitalId, assessmentId, T, onScored, onSeeAll, onFixGaps, elcOeList, onSaveElc }) {
  const [items, setItems] = useState([]);
  const [scores, setScores] = useState({});
  const [saving, setSaving] = useState({});
  const [loading, setLoading] = useState(true);
  const [hidden, setHidden] = useState(false);
  const [error, setError] = useState("");
  // HCO only: which part is on screen (1 or 2), and whether part 1 was finished just now.
  const [part, setPart] = useState(1);
  const [part1JustDone, setPart1JustDone] = useState(false);

  useEffect(() => {
    if (!hospitalId || (programme === "hco" && !assessmentId)) return;
    if (isClosed(programme, hospitalId)) { setHidden(true); setLoading(false); return; }
    let cancelled = false;
    (async () => {
      try {
        let rows = [];
        let scoreRows = [];
        let total = 0;
        if (ELC_PROGRAMMES[programme]) {
          rows = orderElcTen(elcOeList);
          const { data: sData, error: sErr } = await supabase.from("elc_scores")
            .select("oe_code, status").eq("hospital_id", hospitalId).eq("programme", ELC_PROGRAMMES[programme]);
          if (sErr) throw sErr;
          scoreRows = (sData || []).map(s => ({ code: s.oe_code, score: s.status }));
          total = scoreRows.filter(s => s.score).length;
        } else if (programme === "hco") {
          const { data: oeData } = await supabase.from("objective_elements")
            .select("id, chapter_id, text").in("id", HCO_FIRST_20);
          rows = (oeData || []).map(o => ({ code: o.id, chapter: o.chapter_id, text: o.text }));
          const { data: sData, count } = await supabase.from("scores")
            .select("oe_id, score", { count: "exact" }).eq("assessment_id", assessmentId);
          scoreRows = (sData || []).map(s => ({ code: s.oe_id, score: s.score }));
          total = count || 0;
        } else {
          const { data: oeData } = await supabase.from("shco_full_oes")
            .select("oe_code, chapter, text").eq("level", "Core");
          rows = (oeData || []).map(o => ({ code: o.oe_code, chapter: o.chapter, text: o.text }));
          const { data: sData, count } = await supabase.from("shco_full_scores")
            .select("oe_code, score", { count: "exact" }).eq("hospital_id", hospitalId);
          scoreRows = (sData || []).map(s => ({ code: s.oe_code, score: s.score }));
          total = count || 0;
        }
        if (cancelled) return;
        const map = {};
        scoreRows.forEach(s => { if (s.score) map[s.code] = s.score; });
        if (programme === "hco") {
          const twenty = orderHcoTwenty(rows);
          if (hcoHidden(twenty.map(i => i.code), map)) { setHidden(true); setLoading(false); return; }
          // Part 1 already done on an earlier visit: open straight on part 2.
          const firstDone = twenty.slice(0, PART).every(i => map[i.code]);
          setPart(firstDone ? 2 : 1);
          setItems(twenty);
          setScores(map);
          setLoading(false);
          return;
        }
        const ten = ELC_PROGRAMMES[programme] ? rows : pickTen(rows);
        const tenScored = ten.filter(i => map[i.code]).length;
        // Already past the starter: they scored 10+ items elsewhere, without finishing these 10.
        if (total >= 10 && tenScored < ten.length) { setHidden(true); setLoading(false); return; }
        setItems(ten);
        setScores(map);
        setLoading(false);
      } catch (e) {
        if (!cancelled) { console.error("First 10 load failed:", e); setHidden(true); setLoading(false); }
      }
    })();
    return () => { cancelled = true; };
  }, [programme, hospitalId, assessmentId, elcOeList]);

  if (hidden || loading || items.length === 0) return null;

  const isHco = programme === "hco";
  const isElc = !!ELC_PROGRAMMES[programme];
  const labels = LABELS[programme] || LABELS.hco;
  const total = items.length;
  const scoredCount = items.filter(i => scores[i.code]).length;
  const finished = scoredCount === total;
  // HCO shows 10 items at a time; SHCO shows its 10 at once.
  const shown = isHco ? items.slice((part - 1) * PART, part * PART) : items;
  const partDone = shown.every(i => scores[i.code]);

  const score = async (code, value) => {
    setError("");
    setSaving(p => ({ ...p, [code]: true }));
    let err;
    if (isElc) {
      // The programme's own save function updates its scores and the database.
      let ok = false;
      try { ok = onSaveElc ? await onSaveElc(code, value) : false; } catch (_) { ok = false; }
      if (!ok) err = true;
    } else if (programme === "hco") {
      ({ error: err } = await supabase.from("scores").upsert(
        { assessment_id: assessmentId, oe_id: code, score: value, updated_at: new Date().toISOString() },
        { onConflict: "assessment_id,oe_id" }));
    } else {
      ({ error: err } = await supabase.from("shco_full_scores").upsert(
        { hospital_id: hospitalId, oe_code: code, score: value },
        { onConflict: "hospital_id,oe_code" }));
    }
    setSaving(p => ({ ...p, [code]: false }));
    if (err) { setError("Could not save that score. Please try again."); return; }
    const next = { ...scores, [code]: value };
    setScores(p => ({ ...p, [code]: value }));
    if (isHco) {
      const wasAll = items.every(i => scores[i.code]);
      const nowAll = items.every(i => next[i.code]);
      const p1Was = items.slice(0, PART).every(i => scores[i.code]);
      const p1Now = items.slice(0, PART).every(i => next[i.code]);
      if (!p1Was && p1Now && part === 1) { setPart1JustDone(true); track("first20_part1_done"); }
      if (!wasAll && nowAll) track("first20_done");
    }
    if (onScored) onScored(code, value);
  };

  const close = () => {
    try { localStorage.setItem(doneKey(programme, hospitalId), "1"); } catch (_) {}
    setHidden(true);
  };

  const box = { background: T.panel, border: `2px solid ${T.green}`, borderRadius: 12, padding: "16px 18px", marginBottom: 14 };
  const mainBtn = { padding: "10px 18px", borderRadius: 8, border: "none", background: T.green, color: T.panel, fontSize: 14, fontWeight: 800, cursor: "pointer" };
  const quietBtn = { padding: "10px 14px", borderRadius: 8, border: `1px solid ${T.border}`, background: "transparent", color: T.muted, fontSize: 13, cursor: "pointer" };
  const title = isHco ? "YOUR FIRST 20" : "YOUR FIRST 10";

  const counts = (list) => [
    ["In place", list.filter(i => bucket(scores[i.code]) === "in").length, T.green],
    ["Partly", list.filter(i => bucket(scores[i.code]) === "part").length, T.orange],
    ["Not yet", list.filter(i => bucket(scores[i.code]) === "not").length, T.red],
  ];
  const countRow = (list) => (
    <div style={{ display: "flex", gap: 8, flexWrap: "wrap", marginBottom: 12 }}>
      {counts(list).map(([l, n, c]) => (
        <div key={l} style={{ flex: "1 1 90px", padding: "8px 10px", borderRadius: 8, border: `1px solid ${c}55`, background: `${c}12` }}>
          <div style={{ fontSize: 20, fontWeight: 800, color: c }}>{n}</div>
          <div style={{ fontSize: 12, color: T.muted }}>{l}</div>
        </div>
      ))}
    </div>
  );

  // HCO: part 1 was finished just now. Show a short result and offer part 2.
  if (isHco && part === 1 && part1JustDone && partDone && !finished) {
    const firstTen = items.slice(0, PART);
    const inPlace = firstTen.filter(i => scores[i.code] >= 4).length;
    return (
      <div style={box} role="status">
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", gap: 10, marginBottom: 6 }}>
          <div style={{ fontSize: 11, fontWeight: 800, letterSpacing: 1.5, color: T.green }}>{title}: PART 1 DONE</div>
          <div style={{ fontSize: 12, fontWeight: 700, color: T.muted }}>{scoredCount} of {total} done</div>
        </div>
        <div style={{ fontSize: 15, fontWeight: 700, color: T.text, marginBottom: 10, lineHeight: 1.5 }}>
          {inPlace} of 10 key items are in place.
        </div>
        {countRow(firstTen)}
        <div style={{ fontSize: 13, color: T.text, lineHeight: 1.6, marginBottom: 12 }}>
          Next: 10 patient safety items an assessor checks first on a round. About 5 minutes.
        </div>
        <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
          <button onClick={() => { setPart(2); setPart1JustDone(false); }} style={mainBtn}>Do the next 10 →</button>
          <button onClick={close} style={quietBtn}>Hide this</button>
        </div>
      </div>
    );
  }

  if (finished) {
    const inPlace = items.filter(i => bucket(scores[i.code]) === "in").length;
    // HCO: up to 3 items scored below 4, lowest first (ties keep the list order).
    // Entry Level: up to 3 items not Met, Not Met first (ties keep the list order).
    // SHCO: items scored 1 or 2, as before.
    const rank = (c) => isElc ? ELC_RANK[scores[c]] : scores[c];
    const weakest = items.filter(i => isHco || isElc ? bucket(scores[i.code]) !== "in" : scores[i.code] <= 2)
      .map((i, n) => ({ i, n }))
      .sort((a, b) => (rank(a.i.code) - rank(b.i.code)) || (a.n - b.n))
      .map(x => x.i).slice(0, 3);
    return (
      <div style={box} role="status">
        <div style={{ fontSize: 11, fontWeight: 800, letterSpacing: 1.5, color: T.green, marginBottom: 6 }}>{title}: RESULT</div>
        <div style={{ fontSize: 15, fontWeight: 700, color: T.text, marginBottom: 10, lineHeight: 1.5 }}>
          {inPlace} of {total} key items are in place.
        </div>
        {countRow(items)}
        {isHco || isElc ? (
          weakest.length > 0 ? (
            <div style={{ fontSize: 13, color: T.text, lineHeight: 1.6, marginBottom: 12 }}>
              <div style={{ fontWeight: 700, marginBottom: 4 }}>Start with these:</div>
              {weakest.map(i => (
                <div key={i.code} style={{ marginBottom: 4 }}>
                  <span style={{ fontWeight: 700 }}>{i.code}</span> ({CHAPTER_NAMES[i.chapter] || i.chapter}): {i.text}
                </div>
              ))}
            </div>
          ) : (
            <div style={{ fontSize: 13, color: T.text, lineHeight: 1.6, marginBottom: 12 }}>
              No big gaps in these {total}. Score the full list to see the whole picture.
            </div>
          )
        ) : (
          <div style={{ fontSize: 13, color: T.text, lineHeight: 1.6, marginBottom: 12 }}>
            {weakest.length > 0
              ? <>Start with: {weakest.map(i => CHAPTER_NAMES[i.chapter] || i.chapter).join(", ")}.</>
              : <>No big gaps in these 10. Score the full list to see the whole picture.</>}
          </div>
        )}
        <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
          <button onClick={() => { if (!isHco) close(); if (onSeeAll) onSeeAll(); }} style={mainBtn}>Score the full list →</button>
          {isHco && onFixGaps && (
            <button onClick={() => onFixGaps()}
              style={{ ...quietBtn, color: T.text, fontWeight: 700 }}>Fix gaps</button>
          )}
          <button onClick={close} style={quietBtn}>Hide this</button>
        </div>
      </div>
    );
  }

  const shownScored = shown.filter(i => scores[i.code]).length;
  const heading = !isHco
    ? "Score 10 key items, one from each chapter, and see where your hospital stands."
    : part === 1
      ? "Part 1 of 2: score 10 key items, one from each chapter."
      : "Part 2 of 2: score 10 patient safety items an assessor checks first on a round.";

  return (
    <div style={box}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", gap: 10, marginBottom: 6 }}>
        <div style={{ fontSize: 11, fontWeight: 800, letterSpacing: 1.5, color: T.green }}>{title}</div>
        <div style={{ fontSize: 12, fontWeight: 700, color: T.muted }}>{scoredCount} of {total} done</div>
      </div>
      <div style={{ fontSize: 15, fontWeight: 700, color: T.text, marginBottom: 4, lineHeight: 1.5 }}>{heading}</div>
      <div style={{ fontSize: 12.5, color: T.muted, marginBottom: 12 }}>
        {isElc ? "Takes about 5 minutes. Mark each one Met, Partial or Not Met." : "Takes about 5 minutes. 1 means not in place, 5 means fully in place."}
      </div>
      <div style={{ height: 6, borderRadius: 6, background: T.panel2, marginBottom: 14, overflow: "hidden" }}>
        <div style={{ height: "100%", width: `${(scoredCount / total) * 100}%`, background: T.green, transition: "width .2s" }} />
      </div>
      {shown.map((it, idx) => (
        <div key={it.code} style={{ padding: "10px 0", borderTop: idx ? `1px solid ${T.border}` : "none" }}>
          <div style={{ fontSize: 11, color: T.muted, fontWeight: 700, marginBottom: 3 }}>
            {CHAPTER_NAMES[it.chapter] || it.chapter} · {it.code}
          </div>
          <div style={{ fontSize: 13, color: T.text, lineHeight: 1.5, marginBottom: 8 }}>{it.text}</div>
          <div style={{ display: "flex", gap: 6, flexWrap: "wrap" }}>
            {isElc && ELC_BUTTONS.map(({ v, label }) => {
              const on = scores[it.code] === v;
              const b = bucket(v);
              const c = b === "in" ? T.green : b === "part" ? T.orange : T.red;
              return (
                <button key={v} disabled={!!saving[it.code]} onClick={() => score(it.code, v)}
                  style={{ padding: "5px 10px", borderRadius: 7, fontSize: 12.5, fontWeight: 700, cursor: "pointer",
                    ...scoreBtnColors(on, c) }}>
                  {label}
                </button>
              );
            })}
            {!isElc && [1, 2, 3, 4, 5].map(v => {
              const on = scores[it.code] === v;
              const c = v <= 1 ? T.red : v <= 3 ? T.orange : T.green;
              return (
                <button key={v} disabled={!!saving[it.code]} onClick={() => score(it.code, v)}
                  style={{ padding: "5px 10px", borderRadius: 7, fontSize: 12.5, fontWeight: 700, cursor: "pointer",
                    ...scoreBtnColors(on, c) }}>
                  {v} – {labels[v]}
                </button>
              );
            })}
          </div>
        </div>
      ))}
      {isHco && part === 2 && shownScored < shown.length && (
        <div style={{ marginTop: 10 }}>
          <button onClick={() => setPart(1)} style={{ ...quietBtn, padding: "6px 10px", fontSize: 12 }}>← See part 1</button>
        </div>
      )}
      {isHco && part === 1 && partDone && !finished && (
        <div style={{ marginTop: 10 }}>
          <button onClick={() => setPart(2)} style={mainBtn}>Do the next 10 →</button>
        </div>
      )}
      {error && <div role="alert" style={{ fontSize: 12.5, color: T.red, marginTop: 8 }}>{error}</div>}
    </div>
  );
}
