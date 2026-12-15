// "First 10" starter for new users on the HCO Full and SHCO Full dashboards.
// Shows one Core item from each of the 10 chapters, scored right here on the
// dashboard, then a short result card. It hides itself once the hospital has
// already scored 10 or more items in the module, or after the result is closed.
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

const natural = (a, b) => a.localeCompare(b, undefined, { numeric: true, sensitivity: "base" });
const doneKey = (programme, hospitalId) => `ar_first10_closed_${programme}_${hospitalId}`;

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

export default function FirstTen({ programme, hospitalId, assessmentId, T, onScored, onSeeAll }) {
  const [items, setItems] = useState([]);
  const [scores, setScores] = useState({});
  const [saving, setSaving] = useState({});
  const [loading, setLoading] = useState(true);
  const [hidden, setHidden] = useState(false);
  const [error, setError] = useState("");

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
            .select("id, chapter_id, text").eq("level", "CORE");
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
        const ten = pickTen(rows);
        const map = {};
        scoreRows.forEach(s => { if (s.score) map[s.code] = s.score; });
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

  const labels = LABELS[programme] || LABELS.hco;
  const scoredCount = items.filter(i => scores[i.code]).length;
  const finished = scoredCount === items.length;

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
    setScores(p => ({ ...p, [code]: value }));
    if (onScored) onScored(code, value);
  };

  const close = () => {
    try { localStorage.setItem(doneKey(programme, hospitalId), "1"); } catch (_) {}
    setHidden(true);
  };

  const box = { background: T.panel, border: `2px solid ${T.green}`, borderRadius: 12, padding: "16px 18px", marginBottom: 14 };

  if (finished) {
    const inPlace = items.filter(i => scores[i.code] >= 4).length;
    const partly = items.filter(i => scores[i.code] === 2 || scores[i.code] === 3).length;
    const notYet = items.filter(i => scores[i.code] === 1).length;
    const weakest = items.filter(i => scores[i.code] <= 2)
      .sort((a, b) => scores[a.code] - scores[b.code]).slice(0, 3);
    return (
      <div style={box} role="status">
        <div style={{ fontSize: 11, fontWeight: 800, letterSpacing: 1.5, color: T.green, marginBottom: 6 }}>YOUR FIRST 10: RESULT</div>
        <div style={{ fontSize: 15, fontWeight: 700, color: T.text, marginBottom: 10, lineHeight: 1.5 }}>
          {inPlace} of 10 key items are in place.
        </div>
        <div style={{ display: "flex", gap: 8, flexWrap: "wrap", marginBottom: 12 }}>
          {[["In place", inPlace, T.green], ["Partly", partly, T.orange], ["Not yet", notYet, T.red]].map(([l, n, c]) => (
            <div key={l} style={{ flex: "1 1 90px", padding: "8px 10px", borderRadius: 8, border: `1px solid ${c}55`, background: `${c}12` }}>
              <div style={{ fontSize: 20, fontWeight: 800, color: c }}>{n}</div>
              <div style={{ fontSize: 12, color: T.muted }}>{l}</div>
            </div>
          ))}
        </div>
        <div style={{ fontSize: 13, color: T.text, lineHeight: 1.6, marginBottom: 12 }}>
          {weakest.length > 0
            ? <>Start with: {weakest.map(i => CHAPTER_NAMES[i.chapter] || i.chapter).join(", ")}.</>
            : <>No big gaps in these 10. Score the full list to see the whole picture.</>}
        </div>
        <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
          <button onClick={() => { close(); if (onSeeAll) onSeeAll(); }}
            style={{ padding: "10px 18px", borderRadius: 8, border: "none", background: T.green, color: T.panel, fontSize: 14, fontWeight: 800, cursor: "pointer" }}>
            Score the full list →
          </button>
          <button onClick={close}
            style={{ padding: "10px 14px", borderRadius: 8, border: `1px solid ${T.border}`, background: "transparent", color: T.muted, fontSize: 13, cursor: "pointer" }}>
            Hide this
          </button>
        </div>
      </div>
    );
  }

  return (
    <div style={box}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", gap: 10, marginBottom: 6 }}>
        <div style={{ fontSize: 11, fontWeight: 800, letterSpacing: 1.5, color: T.green }}>YOUR FIRST 10</div>
        <div style={{ fontSize: 12, fontWeight: 700, color: T.muted }}>{scoredCount} of 10 done</div>
      </div>
      <div style={{ fontSize: 15, fontWeight: 700, color: T.text, marginBottom: 4, lineHeight: 1.5 }}>
        Score 10 key items, one from each chapter, and see where your hospital stands.
      </div>
      <div style={{ fontSize: 12.5, color: T.muted, marginBottom: 12 }}>Takes about 5 minutes. 1 means not in place, 5 means fully in place.</div>
      <div style={{ height: 6, borderRadius: 6, background: T.panel2, marginBottom: 14, overflow: "hidden" }}>
        <div style={{ height: "100%", width: `${scoredCount * 10}%`, background: T.green, transition: "width .2s" }} />
      </div>
      {items.map((it, idx) => (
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
      {error && <div role="alert" style={{ fontSize: 12.5, color: T.red, marginTop: 8 }}>{error}</div>}
    </div>
  );
}
