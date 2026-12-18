import { createElement as el, useEffect, useRef, useState } from "react";
import AuthForm from "./AuthForm";
import { loadQuickCheck } from "./QuickCheck";
import { mountLanding } from "./landingView";

function authMode() {
  const hash = window.location.hash;
  return hash === "#login" || hash === "#signup" ? hash.slice(1) : null;
}

function AccountPanel({ mode, onLogin, onClose, onQuickCheck }) {
  const [saved] = useState(loadQuickCheck);
  const score = saved && saved.answers.every(n => [0, 1, 2].includes(n))
    ? saved.answers.reduce((total, n) => total + n, 0)
    : null;
  useEffect(() => {
    window.scrollTo(0, 0);
    const escape = e => {
      if (e.key === "Escape" && e.target === document.body) onClose();
    };
    window.addEventListener("keydown", escape);
    return () => window.removeEventListener("keydown", escape);
  }, [onClose]);
  return el("main", { style: { background: "#effaf6", color: "#153c35", minHeight: "100dvh", padding: "24px 14px", boxSizing: "border-box" } },
    el("div", { style: { maxWidth: 440, margin: "0 auto" } },
      el("button", { type: "button", onClick: onClose, style: { cursor: "pointer", border: 0, background: "transparent", color: "#006149", fontWeight: 700, fontSize: 16, padding: "10px 0 20px" } }, "Back to AccredReady"),
      score !== null && mode === "signup" && el("aside", { style: { padding: 16, background: "#d5f3e7", borderRadius: 12, marginBottom: 16 } },
        el("strong", null, "Your readiness check · " + score + " / 20"),
        el("p", null, "This result is saved in this browser for seven days from completion. You can review your gaps before signing up."),
        el("button", { type: "button", onClick: onQuickCheck, style: { border: 0, padding: 0, background: "none", cursor: "pointer", color: "#005a45", fontSize: 16, textDecoration: "underline" } }, "Review my results")
      ),
      el(AuthForm, { key: mode, variant: "embedded", initialMode: mode, onLogin })
    )
  );
}

function Landing({ onQuickCheck }) {
  const host = useRef(null);
  const start = useRef(onQuickCheck);
  useEffect(() => { start.current = onQuickCheck; }, [onQuickCheck]);
  useEffect(() => mountLanding(host.current, () => start.current()), []);
  return el("div", { ref: host, id: "hp-root" });
}

function backHome() {
  window.history.replaceState(window.history.state, "", window.location.pathname + window.location.search);
  window.dispatchEvent(new Event("hashchange"));
}

export default function HomepageScreen({ onLogin, onQuickCheck }) {
  const [mode, setMode] = useState(authMode);
  useEffect(() => {
    const sync = () => setMode(authMode());
    window.addEventListener("hashchange", sync);
    window.addEventListener("popstate", sync);
    return () => {
      window.removeEventListener("hashchange", sync);
      window.removeEventListener("popstate", sync);
    };
  }, []);
  return mode
    ? el(AccountPanel, { mode, onLogin, onQuickCheck, onClose: backHome })
    : el(Landing, { onQuickCheck });
}
