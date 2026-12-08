import React, { useState } from "react";
import { supabase } from "../supabaseClient";

// 10-question self-check, open to anyone from the home page and /quick-check (no sign-up).
// The answers stay in the visitor's browser, so that after sign-up the same result can be
// shown with the free document, without asking again. Nothing is sent to our servers.
// Order = the order in which gaps are listed (patient safety first).
// Each item is based on a Core objective element in both HCO Full and SHCO Full.
// Score bands and actions are our own suggestions, not NABH rules.
const QUESTIONS = [
  ["Do staff follow a set way of handing over patients between shifts and units?", "Patient hand-over", "Use one hand-over format on every shift, starting with one ward."],
  ["Do staff check at least two patient identifiers before giving care?", "Patient identification", "Choose two identifiers and put them on every wristband and form."],
  ["Do you have a list of high-risk and look-alike, sound-alike medicines, and a safe way to store them?", "High-risk medicines", "Make the list this week and label the storage places."],
  ["Does the person doing the procedure take the informed consent?", "Informed consent", "Check 10 recent consent forms for who signed them."],
  ["Do you check and record whether staff follow hand hygiene?", "Hand hygiene checks", "Observe one area this week and write down the result."],
  ["Do staff report incidents, and do you record the action taken?", "Incident reporting", "Start a one-page incident form and a register."],
  ["Are patient-care staff trained in CPR, with records?", "CPR training", "List who is trained and book the rest."],
  ["Do you have a working fire and evacuation plan?", "Fire and evacuation", "Check exit routes and equipment, then run a drill."],
  ["Do you have one up-to-date list of all licences with expiry dates?", "Licence list", "Collect every licence into one list with renewal dates."],
  ["Do you review medical records regularly?", "Medical record review", "Pick a small sample of files each month and note what is missing."],
];

const ANSWERS = [["Yes, and we can show proof", 2], ["Partly", 1], ["No, or not sure", 0]];

// The free document is from the AAC chapter, which trial users can already download.
const DOCS = {
  shco: { fn: "download-v2-policy", code: "AAC.7", body: {} },
  hco: { fn: "download-v2-hco-document", code: "AAC.10", body: { document_type: "policy" } },
};

const STORE_KEY = "ar_quickcheck";
const KEEP_FOR = 7 * 24 * 60 * 60 * 1000;

// Event names only: no answers, scores or personal details.
const track = (name) => { if (window.gtag) window.gtag("event", name); };

export function loadQuickCheck() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORE_KEY));
    const complete = saved && DOCS[saved.beds] && Array.isArray(saved.answers) && saved.answers.length === QUESTIONS.length;
    return complete && Date.now() - saved.at < KEEP_FOR ? saved : null;
  } catch (_) { return null; }
}

function storeQuickCheck(beds, answers) {
  try { localStorage.setItem(STORE_KEY, JSON.stringify({ beds, answers, at: Date.now() })); } catch (_) {}
}

export function clearQuickCheck() {
  try { localStorage.removeItem(STORE_KEY); } catch (_) {}
}

export function trackQuickCheckSignup() { track("quick_check_signup"); }

const green = "#065f46";
const ink = "#10241d";
const muted = "#4b6259";

const S = {
  page: { minHeight: "100vh", background: "#064e3b", display: "flex", alignItems: "flex-start", justifyContent: "center", padding: "32px 16px", fontFamily: "Figtree,Inter,system-ui,sans-serif", color: ink },
  card: { background: "#fff", borderRadius: 16, padding: 24, width: "100%", maxWidth: 440, boxShadow: "0 20px 50px rgba(0,0,0,.3)" },
  h1: { fontSize: 23, lineHeight: 1.25, margin: "0 0 8px" },
  h2: { fontSize: 20, lineHeight: 1.35, margin: "14px 0 18px" },
  p: { color: muted, fontSize: 15, lineHeight: 1.5, margin: "0 0 14px" },
  option: { width: "100%", padding: 14, borderRadius: 10, border: "1.5px solid #cbd9d3", background: "#fff", color: ink, fontWeight: 700, fontSize: 15, cursor: "pointer", marginTop: 10, textAlign: "left", fontFamily: "inherit" },
  main: { width: "100%", padding: 14, borderRadius: 10, border: `1.5px solid ${green}`, background: green, color: "#fff", fontWeight: 700, fontSize: 15, cursor: "pointer", marginTop: 10, fontFamily: "inherit" },
  link: { width: "100%", padding: 12, border: 0, background: "transparent", color: muted, fontWeight: 600, fontSize: 13, cursor: "pointer", marginTop: 8, fontFamily: "inherit" },
  offer: { border: "1.5px solid #059669", background: "#ecfdf5", borderRadius: 10, padding: 14, marginTop: 14 },
  small: { fontSize: 12, color: "#6b7f77", textAlign: "center", margin: "14px 0 0" },
};

// member = false: public visitor. onSignUp and onExit are used.
// member = true: just signed up. Shows the saved result and the free document. onDone is used.
export default function QuickCheck({ member = false, hospitalName, onDone, onSignUp, onExit, ConsentModal, consentVersion }) {
  const [saved] = useState(loadQuickCheck);
  const [beds, setBeds] = useState(saved ? saved.beds : null);
  const [answers, setAnswers] = useState(saved ? saved.answers : []);
  const [step, setStep] = useState(saved ? QUESTIONS.length : 0);
  const [consentOpen, setConsentOpen] = useState(false);
  const [consent, setConsent] = useState(false);
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");

  const cleanHospital = (hospitalName || "Hospital").replace(/\s+(New|Trial|Active|Expired)$/i, "").trim();

  const chooseBeds = (value) => { setBeds(value); track("quick_check_start"); };

  const answer = (value) => {
    const next = [...answers];
    next[step] = value;
    setAnswers(next);
    setStep(step + 1);
    if (step + 1 === QUESTIONS.length) {
      storeQuickCheck(beds, next);
      track("quick_check_finish");
    }
  };

  const download = async () => {
    setConsentOpen(false);
    setBusy(true);
    setMessage("Preparing your document…");
    try {
      const doc = DOCS[beds];
      const { data: { session } } = await supabase.auth.getSession();
      if (!session) throw new Error("Your session has expired. Please sign in again.");
      const res = await fetch(`${supabase.functionsUrl}/${doc.fn}`, {
        method: "POST",
        headers: { "Content-Type": "application/json", apikey: supabase.supabaseKey, Authorization: `Bearer ${session.access_token}` },
        body: JSON.stringify({ standard_code: doc.code, ...doc.body, hospital_name: cleanHospital, consent_acknowledged: true, consent_version: consentVersion }),
      });
      if (!res.ok) {
        let msg = `Download failed (HTTP ${res.status}).`;
        try { const j = await res.json(); if (j?.error) msg = j.error; } catch (_) {}
        throw new Error(msg);
      }
      const url = URL.createObjectURL(await res.blob());
      const a = document.createElement("a");
      a.href = url;
      a.download = `Continuity_of_care_and_handover_policy_${cleanHospital.replace(/[^a-zA-Z0-9]/g, "_")}.docx`;
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 10000);
      setMessage("Saved to your downloads.");
      track("quick_check_download");
    } catch (e) {
      console.error("Quick check download failed:", e);
      setMessage(e.message || "Could not download the document.");
    }
    setBusy(false);
  };

  let content;
  if (!beds) {
    content = (
      <>
        <h1 style={S.h1}>How ready is your hospital?</h1>
        <p style={S.p}>10 quick questions. About 3 minutes. No sign-up needed to see your score and top 3 gaps.</p>
        <div style={{ fontWeight: 700, fontSize: 15 }}>How many beds do you have?</div>
        <button style={S.option} onClick={() => chooseBeds("shco")}>Up to 50 beds</button>
        <button style={S.option} onClick={() => chooseBeds("hco")}>51 beds or more</button>
        <button style={S.link} onClick={onExit}>Back to home page</button>
      </>
    );
  } else if (step < QUESTIONS.length) {
    content = (
      <>
        <div style={{ height: 6, background: "#e3ece8", borderRadius: 4, overflow: "hidden" }}>
          <div style={{ height: "100%", width: `${step * 10}%`, background: "#059669" }} />
        </div>
        <div style={{ ...S.small, textAlign: "left" }}>Question {step + 1} of {QUESTIONS.length}</div>
        <h2 style={S.h2}>{QUESTIONS[step][0]}</h2>
        {ANSWERS.map(([label, value]) => (
          <button key={`${step}-${value}`} style={S.option} onClick={() => answer(value)}>{label}</button>
        ))}
        <button style={S.link} onClick={() => (step === 0 ? setBeds(null) : setStep(step - 1))}>Back</button>
        <button style={{ ...S.link, marginTop: 0 }} onClick={onExit}>Back to home page</button>
      </>
    );
  } else {
    const score = answers.reduce((total, v) => total + v, 0);
    const [band, colour] = score >= 16 ? ["Good start. Now check every standard.", "#047857"]
      : score >= 10 ? ["Some important gaps to close.", "#b45309"]
      : ["Several basics need work.", "#b91c1c"];
    const gaps = QUESTIONS.map((q, i) => ({ q, i, v: answers[i] }))
      .filter((g) => g.v < 2)
      .sort((a, b) => a.v - b.v || a.i - b.i)
      .slice(0, 3);
    content = (
      <>
        <div style={{ fontSize: 52, fontWeight: 800, textAlign: "center", color: colour }}>
          {score}<span style={{ fontSize: 22, color: "#6b7f77" }}> / 20</span>
        </div>
        <div style={{ textAlign: "center", fontWeight: 700, color: colour, marginBottom: 16 }}>{band}</div>
        {gaps.length > 0 && <div style={{ fontWeight: 700, fontSize: 15, marginBottom: 10 }}>Fix these first</div>}
        {gaps.map((g) => (
          <div key={g.i} style={{ border: "1.5px solid #f3d3a6", background: "#fffaf0", borderRadius: 10, padding: 12, marginBottom: 8 }}>
            <div style={{ fontWeight: 700, fontSize: 14, marginBottom: 3 }}>{g.q[1]}</div>
            <div style={{ fontSize: 13, color: muted }}>{g.q[2]}</div>
          </div>
        ))}
        {member ? (
          <>
            <div style={S.offer}>
              <div style={{ fontWeight: 700, fontSize: 14 }}>Your ready document: Continuity of care and hand-over policy</div>
              <div style={{ fontSize: 13, color: muted, marginTop: 6 }}>With your hospital's name on it. Included in your free trial.</div>
            </div>
            <button style={{ ...S.main, opacity: busy ? 0.6 : 1 }} disabled={busy} onClick={() => { setConsent(false); setConsentOpen(true); }}>Download the document</button>
            {message && <div role="status" style={S.small}>{message}</div>}
            <button style={S.main} onClick={onDone}>Start full scoring</button>
          </>
        ) : (
          <>
            <div style={S.offer}>
              <div style={{ fontWeight: 700, fontSize: 14 }}>Want the detail?</div>
              <div style={{ fontSize: 13, color: muted, marginTop: 6 }}>Sign up free to check every standard and get a ready hand-over policy with your hospital's name on it.</div>
            </div>
            <button style={S.main} onClick={() => { track("quick_check_signup_click"); onSignUp(); }}>Sign up free</button>
            <button style={S.link} onClick={() => { clearQuickCheck(); setBeds(null); setStep(0); setAnswers([]); }}>Take the check again</button>
            <button style={{ ...S.link, marginTop: 0 }} onClick={onExit}>Back to home page</button>
          </>
        )}
        <div style={S.small}>This is a quick self-check, not a NABH assessment.</div>
      </>
    );
  }

  return (
    <div style={S.page}>
      <div style={S.card}>{content}</div>
      {member && <ConsentModal open={consentOpen} docLabel="Continuity of care and hand-over policy" checked={consent} onCheck={setConsent} onCancel={() => setConsentOpen(false)} onConfirm={download} />}
    </div>
  );
}
