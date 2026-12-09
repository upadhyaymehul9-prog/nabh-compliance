// "Start here" box for new users on the SHCO Full and HCO Full dashboards:
// one button that downloads the AAC.1 policy with the hospital's name on it.
// It goes away after the first document download in this browser.
import React, { useState } from "react";
import { supabase } from "../supabaseClient";

const key = (hospitalId) => `ar_downloaded_${hospitalId}`;

export function markFirstDownload(hospitalId) {
  try { if (hospitalId) localStorage.setItem(key(hospitalId), "1"); } catch (_) {}
}

function hasDownloaded(hospitalId) {
  try { return localStorage.getItem(key(hospitalId)) === "1"; } catch (_) { return false; }
}

export default function StartHere({ programme, hospitalId, hospitalName, T, ConsentModal, consentVersion, onNavPricing }) {
  const [asking, setAsking] = useState(false);
  const [checked, setChecked] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [done, setDone] = useState(false);

  if (!hospitalId || (!done && hasDownloaded(hospitalId))) return null;

  const download = async () => {
    setBusy(true);
    setError("");
    const cleanHospital = (hospitalName || "Hospital").replace(/\s+(New|Trial|Active|Expired)$/i, "").trim();
    let upgradeRequired = false;
    try {
      const { data: { session } } = await supabase.auth.getSession();
      if (!session) throw new Error("Your session has expired. Please sign in again.");

      let fn = "download-v2-policy";
      let target = { standard_code: "AAC.1" };
      if (programme === "hco") {
        const { data, error: findError } = await supabase.from("hco_documents")
          .select("id").eq("standard_code", "AAC.1").eq("document_type", "policy").limit(1);
        if (findError || !data?.length) throw new Error("Could not find the policy. Please try again.");
        fn = "download-v2-hco-document";
        target = { document_id: data[0].id };
      }

      // Called directly: supabase.functions.invoke corrupts .docx files.
      const res = await fetch(`${supabase.functionsUrl}/${fn}`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          apikey: supabase.supabaseKey,
          Authorization: `Bearer ${session.access_token}`,
        },
        body: JSON.stringify({ ...target, hospital_name: cleanHospital, consent_acknowledged: true, consent_version: consentVersion }),
      });
      if (!res.ok) {
        let msg = `Download failed (HTTP ${res.status}).`;
        try {
          const j = await res.json();
          if (j?.error) msg = j.error;
          if (j?.upgrade_required) upgradeRequired = true;
        } catch (_) {}
        throw new Error(msg);
      }
      const url = URL.createObjectURL(await res.blob());
      const a = document.createElement("a");
      a.href = url;
      a.download = `AAC.1_policy_${cleanHospital.replace(/[^a-zA-Z0-9]/g, "_")}.docx`;
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 10000);
      markFirstDownload(hospitalId);
      setDone(true);
    } catch (e) {
      console.error("Start here download failed:", e);
      setError(e.message || "Could not download the policy.");
      if (upgradeRequired && onNavPricing) onNavPricing();
    }
    setBusy(false);
  };

  return (
    <div style={{ background: T.panel, border: `2px solid ${T.gold}`, borderRadius: 12, padding: "16px 18px", marginBottom: 14 }}>
      {done ? (
        <div role="status">
          <div style={{ fontSize: 15, fontWeight: 800, color: T.green, marginBottom: 4 }}>Your first policy is downloaded</div>
          <div style={{ fontSize: 13, color: T.text, lineHeight: 1.6 }}>
            Open the file from your Downloads folder. You will find more documents under Score OEs.
          </div>
        </div>
      ) : (
        <>
          <div style={{ fontSize: 11, fontWeight: 800, letterSpacing: 1.5, color: T.gold, marginBottom: 6 }}>START HERE</div>
          <div style={{ fontSize: 15, fontWeight: 700, color: T.text, marginBottom: 12, lineHeight: 1.5 }}>
            Get your first policy with your hospital's name on it.
          </div>
          <button onClick={() => setAsking(true)} disabled={busy}
            style={{ padding: "11px 20px", borderRadius: 8, border: "none", background: T.gold, color: T.panel, fontSize: 14, fontWeight: 800, cursor: busy ? "default" : "pointer", opacity: busy ? 0.6 : 1 }}>
            {busy ? "Preparing your policy…" : "⬇ Download my first policy"}
          </button>
          {error && <div role="alert" style={{ fontSize: 12.5, color: T.red, marginTop: 10 }}>{error}</div>}
        </>
      )}
      <ConsentModal
        open={asking}
        docLabel="AAC.1 policy"
        checked={checked}
        onCheck={setChecked}
        onCancel={() => { setAsking(false); setChecked(false); }}
        onConfirm={() => { setAsking(false); setChecked(false); download(); }}
      />
    </div>
  );
}
