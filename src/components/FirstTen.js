// Starter card for new users on the HCO Full and SHCO Full dashboards.
// HCO Full: "Your first 20", a fixed list Mk picked (Dec 29 2026), in two parts of 10.
//   Part 1 is the old first 10 (one Core item per chapter), so earlier scores still count.
//   Part 2 is 10 patient safety Core items an assessor checks first on a round.
//   Hidden once the hospital has 10 or more scores outside these 20, or after Hide this.
//   The result card stays when Score the full list or Fix gaps is pressed.
// SHCO Full: "Your first 10", one Core item from each chapter, as before.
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

const natural = (a, b) => a.localeCompare(b, undefined, { numeric: true, sensitivity: "base" });
// HCO uses a new key, so someone who closed the old first 10 sees part 2 once.
const doneKey = (programme, hospitalId) => programme === "hco"
  ? `ar_first20_closed_hco_${hospitalId}`
  : `ar_first10_closed_${programme}_${hospitalId}`;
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

export default function FirstTen({ programme, hospitalId, assessmentId, T, onScored, onSeeAll, onFixGaps }) {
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
        if (programme === "hco") {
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
        const ten = pickTen(rows);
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
  }, [programme, hospitalId, assessmentId]);

  if (hidden || loading || items.length === 0) return null;

  const isHco = programme === "hco";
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
    if (programme === "hco") {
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
    ["In place", list.filter(i => scores[i.code] >= 4).length, T.green],
    ["Partly", list.filter(i => scores[i.code] === 2 || scores[i.code] === 3).length, T.orange],
    ["Not yet", list.filter(i => scores[i.code] === 1).length, T.red],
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
    const inPlace = items.filter(i => scores[i.code] >= 4).length;
    // HCO: up to 3 items scored below 4, lowest first (ties keep the list order).
    // SHCO: items scored 1 or 2, as before.
    const weakest = items.filter(i => isHco ? scores[i.code] < 4 : scores[i.code] <= 2)
      .map((i, n) => ({ i, n }))
      .sort((a, b) => (scores[a.i.code] - scores[b.i.code]) || (a.n - b.n))
      .map(x => x.i).slice(0, 3);
    return (
      <div style={box} role="status">
        <div style={{ fontSize: 11, fontWeight: 800, letterSpacing: 1.5, color: T.green, marginBottom: 6 }}>{title}: RESULT</div>
        <div style={{ fontSize: 15, fontWeight: 700, color: T.text, marginBottom: 10, lineHeight: 1.5 }}>
          {inPlace} of {total} key items are in place.
        </div>
        {countRow(items)}
        {isHco ? (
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
              No big gaps in these 20. Score the full list to see the whole picture.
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
      <div style={{ fontSize: 12.5, color: T.muted, marginBottom: 12 }}>Takes about 5 minutes. 1 means not in place, 5 means fully in place.</div>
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
            {[1, 2, 3, 4, 5].map(v => {
              const on = scores[it.code] === v;
              const c = v <= 1 ? T.red : v <= 3 ? T.orange : T.green;
              return (
                <button key={v} disabled={!!saving[it.code]} onClick={() => score(it.code, v)}
                  style={{ padding: "5px 10px", borderRadius: 7, fontSize: 12.5, fontWeight: 700, cursor: "pointer",
                    background: on ? `${c}30` : T.panel2, border: `1px solid ${on ? c : `${c}40`}`, color: on ? c : T.muted }}>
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
