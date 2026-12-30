import { useState, useEffect } from "react";
import AuthForm from "./AuthForm";

// Read the address once, when the app first loads. App.js resets the address
// for its back-button handling before this screen mounts, which would lose
// ?start= (tool boxes on guide pages) and #signup (Start free trial links).
let initialHash = '';
try {
  initialHash = window.location.hash;
  const start = new URLSearchParams(window.location.search).get('start');
  if (start && /^[a-z_]{3,20}$/.test(start)) localStorage.setItem('ar_start_programme', start);
} catch (e) { /* storage blocked: sign-up still works, user picks the programme */ }

const YOUTUBE_PROMO_ID = "dce5A6swkhY";
const YOUTUBE_PROMO_URL = `https://www.youtube.com/watch?v=${YOUTUBE_PROMO_ID}`;
const FOUNDER_LINKEDIN_URL = "https://www.linkedin.com/in/dr-mehul-upadhyay-039a07197";
const COMPANY_LINKEDIN_URL = "https://www.linkedin.com/company/135244094/";

const CONTACT_EMAIL = "care@accredready.in";

export default function HomepageScreen({ onLogin, onQuickCheck }) {
  const [menuOpen, setMenuOpen] = useState(false);
  const [contactSubject, setContactSubject] = useState(null); // null = contact box closed
  const [emailCopied, setEmailCopied] = useState(false);

  const openContact = (e, subject = "") => {
    e.preventDefault();
    setEmailCopied(false);
    setContactSubject(subject);
  };
  const copyEmail = () => {
    navigator.clipboard?.writeText(CONTACT_EMAIL).then(() => setEmailCopied(true)).catch(() => {});
  };

  useEffect(() => {
    if (contactSubject === null) return;
    const onKey = e => { if (e.key === "Escape") setContactSubject(null); };
    document.addEventListener("keydown", onKey);
    return () => document.removeEventListener("keydown", onKey);
  }, [contactSubject]);
  const [authCardMode, setAuthCardMode] = useState("signup");
  const [showHeroFilm, setShowHeroFilm] = useState(false);

  // Brand film plays only on wide screens, with motion allowed, and not on Save-Data connections.
  useEffect(() => {
    const wide = window.matchMedia("(min-width: 961px)");
    const calm = window.matchMedia("(prefers-reduced-motion: reduce)");
    const saveData = navigator.connection && navigator.connection.saveData;
    const update = () => setShowHeroFilm(wide.matches && !calm.matches && !saveData);
    update();
    wide.addEventListener("change", update);
    return () => wide.removeEventListener("change", update);
  }, []);

  const goToAuth = (mode) => {
    setMenuOpen(false);
    setAuthCardMode(mode);
    document.getElementById('hero-auth-card')?.scrollIntoView({ behavior: "smooth", block: "center" });
  };

  useEffect(() => {
    if (!document.querySelector('link[data-figtree]')) {
      const link = document.createElement('link');
      link.rel = 'stylesheet';
      link.setAttribute('data-figtree', '1');
      link.href = 'https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400..800;1,9..40,400&family=Fraunces:ital,opsz,wght@1,9..144,400&display=swap';
      document.head.appendChild(link);
    }
    document.documentElement.style.scrollBehavior = 'smooth';
  }, []);

  // Marketing pages (nabh-accreditation-software.html etc.) link their
  // "Start free trial" / "Get started" CTAs to https://accredready.in/#signup
  // so a visitor lands directly on the embedded sign-up card instead of
  // just the bare homepage.
  useEffect(() => {
    // Use the hash from first load once (see initialHash above), then forget it.
    const hash = window.location.hash || initialHash;
    initialHash = '';
    if (hash === '#signup' || hash === '#login') {
      const mode = hash === '#login' ? 'login' : 'signup';
      const t = setTimeout(() => {
        goToAuth(mode);
        window.history.replaceState(null, '', window.location.pathname + window.location.search);
      }, 150);
      return () => clearTimeout(t);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => {
    const header = document.getElementById('hp-header');
    if (!header) return;
    const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 8);
    window.addEventListener('scroll', onScroll, { passive: true });
    return () => {
      window.removeEventListener('scroll', onScroll);
      document.documentElement.style.scrollBehavior = '';
    };
  }, []);

  return (
    <div id="hp-root">
      <style>{`
        /* ── TOKENS + BASE ── */
        #hp-root {
          --brand:       #065F46;
          --brand-dark:  #064E3B;
          --brand-mid:   #047857;
          --brand-bg:    #ECFDF5;
          --brand-light: #A7F3D0;
          --teal:        #0891B2;
          --amber:       #D97706;
          --amber-dark:  #B45309;
          --amber-bg:    #FFFBEB;
          --surface:     #F8FAFC;
          --border:      #E2E8F0;
          --text:        #1E293B;
          --muted:       #475569;
          --subtle:      #94A3B8;
          --white:       #FFFFFF;
          --shadow-sm:   0 1px 3px rgba(0,0,0,.07), 0 1px 2px rgba(0,0,0,.04);
          --shadow-md:   0 4px 14px rgba(0,0,0,.08), 0 2px 4px rgba(0,0,0,.04);
          --shadow-lg:   0 10px 30px rgba(0,0,0,.10), 0 4px 8px rgba(0,0,0,.05);
          font-family: 'DM Sans', system-ui, -apple-system, sans-serif;
          color: var(--text);
          background: var(--white);
          line-height: 1.6;
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }
        #hp-root *, #hp-root *::before, #hp-root *::after { margin: 0; padding: 0; box-sizing: border-box; }
        #hp-root a { color: inherit; text-decoration: none; }
        #hp-root .ff { font-family: 'DM Sans', system-ui, sans-serif; }
        #hp-root .wrap { max-width: 1100px; margin: 0 auto; padding: 0 24px; }

        /* ── TYPOGRAPHY ATOMS ── */
        #hp-root .eyebrow {
          display: inline-flex; align-items: center; gap: 7px;
          font-family: 'DM Sans', sans-serif; font-size: 11.5px; font-weight: 700;
          letter-spacing: .15em; text-transform: uppercase; color: var(--teal);
        }
        #hp-root .eyebrow.on-dark { color: #5EEAD4; }
        #hp-root .eyebrow.amber   { color: var(--amber); }
        #hp-root .sec-head { max-width: 58ch; margin-bottom: 52px; }
        #hp-root .sec-head.center { margin-left: auto; margin-right: auto; text-align: center; }
        #hp-root .sec-head h2 {
          font-family: 'DM Sans', sans-serif;
          font-size: clamp(26px, 3.2vw, 40px); font-weight: 800; color: var(--text);
          line-height: 1.13; margin-top: 14px; letter-spacing: -.025em;
        }
        #hp-root .sec-head h2 .hi    { color: var(--brand); }
        #hp-root .sec-head h2 .amber { color: var(--amber-dark); }
        #hp-root .si { font-family: 'Fraunces', Georgia, serif; font-style: italic; font-weight: 400; color: #c69a5c; }
        #hp-root .sec-head p { margin-top: 16px; color: var(--muted); font-size: 16px; line-height: 1.75; }
        #hp-root .sec-head.on-dark h2 { color: #fff; }
        #hp-root .sec-head.on-dark p  { color: #A7C4BA; }

        /* ── BUTTONS ── */
        #hp-root .btn {
          display: inline-flex; align-items: center; gap: 7px;
          font-family: 'DM Sans', sans-serif; font-weight: 700; font-size: 14.5px;
          border-radius: 9px; padding: 10px 22px; cursor: pointer; border: none;
          min-height: 44px;
          transition: background .15s ease, box-shadow .2s cubic-bezier(0.175, 0.885, 0.32, 1.1), border-color .15s ease;
          line-height: 1; text-align: center; white-space: nowrap;
        }
        #hp-root .btn:focus-visible { outline: 2px solid var(--teal); outline-offset: 2px; }
        #hp-root .btn-primary { background: var(--brand); color: #fff; box-shadow: 0 1px 3px rgba(6,95,70,.25); }
        #hp-root .btn-primary:hover { background: var(--brand-dark); box-shadow: var(--shadow-md); }
        #hp-root .btn-amber { background: var(--amber); color: #fff; box-shadow: 0 1px 3px rgba(217,119,6,.25); }
        #hp-root .btn-amber:hover { background: var(--amber-dark); box-shadow: 0 4px 14px rgba(217,119,6,.35); }
        #hp-root .btn-ghost-white { background: rgba(255,255,255,.1); color: #fff; border: 1.5px solid rgba(255,255,255,.2); backdrop-filter: blur(4px); }
        #hp-root .btn-ghost-white:hover { background: rgba(255,255,255,.18); border-color: rgba(255,255,255,.4); }
        #hp-root .btn-lg { padding: 13px 30px; font-size: 15.5px; border-radius: 10px; }
        #hp-root .btn-check { background: #fff; color: var(--brand-dark); box-shadow: 0 4px 18px rgba(0,0,0,.25); white-space: normal; line-height: 1.35; justify-content: center; }
        #hp-root .btn-check:hover { background: var(--brand-bg); }

        /* ── BADGES / TAGS ── */
        #hp-root .tag {
          display: inline-block; font-family: 'DM Sans', sans-serif;
          font-size: 11px; font-weight: 700; letter-spacing: .06em; text-transform: uppercase;
          padding: 4px 12px; border-radius: 100px; white-space: nowrap;
        }
        #hp-root .tag-founder { background: var(--amber-bg); color: var(--amber-dark); }
        #hp-root .tag-expert  { background: var(--brand-bg); color: var(--brand-mid); }
        #hp-root .badge-live {
          font-size: 9.5px; font-family: 'DM Sans', sans-serif; font-weight: 700;
          letter-spacing: .08em; text-transform: uppercase;
          background: #059669; color: #fff; padding: 2px 8px; border-radius: 4px; vertical-align: middle;
        }
        #hp-root .badge-soon {
          font-size: 9.5px; font-family: 'DM Sans', sans-serif; font-weight: 700;
          letter-spacing: .08em; text-transform: uppercase;
          background: transparent; color: #6EE7B7; border: 1px solid rgba(110,231,183,.4);
          padding: 2px 8px; border-radius: 4px; vertical-align: middle;
        }
        #hp-root .badge-soon-warm {
          font-size: 9.5px; font-family: 'DM Sans', sans-serif; font-weight: 700;
          letter-spacing: .08em; text-transform: uppercase;
          background: var(--amber-bg); color: var(--amber); padding: 2px 9px; border-radius: 5px;
        }

        /* ── NAV ── */
        #hp-root header {
          position: sticky; top: 0; z-index: 100;
          background: rgba(255,255,255,.93);
          backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
          border-bottom: 1px solid var(--border); transition: box-shadow .2s ease;
        }
        #hp-root header.scrolled { box-shadow: 0 2px 14px rgba(0,0,0,.06); }
        #hp-root nav { display: flex; align-items: center; justify-content: space-between; height: 66px; gap: 12px; }
        #hp-root .logo { display: flex; align-items: center; gap: 10px; font-family: 'DM Sans', sans-serif; font-weight: 700; font-size: 18px; color: var(--text); }
        #hp-root .logo-mark {
          width: 35px; height: 35px; border-radius: 9px; background: var(--brand);
          display: flex; align-items: center; justify-content: center;
          font-family: 'DM Sans', sans-serif; font-weight: 800; font-size: 17px;
          color: #fff; letter-spacing: -.02em; flex-shrink: 0;
        }
        #hp-root .logo-name b { color: var(--brand); }
        #hp-root .navlinks { display: flex; align-items: center; gap: 4px; font-size: 14px; }
        #hp-root .navlinks a.nav-link { padding: 6px 13px; border-radius: 8px; color: var(--muted); font-weight: 500; transition: background .15s, color .15s; min-height: 44px; display: inline-flex; align-items: center; }
        #hp-root .navlinks a.nav-link:hover { color: var(--text); background: var(--surface); }
        #hp-root .navlinks a.nav-link:focus-visible { outline: 2px solid var(--teal); outline-offset: 2px; }
        #hp-root .nav-right { display: flex; align-items: center; gap: 4px; }
        #hp-root .menu-toggle {
          display: none; align-items: center; justify-content: center;
          width: 44px; height: 44px; border-radius: 10px; border: 1px solid var(--border);
          background: var(--white); color: var(--text); cursor: pointer;
        }
        #hp-root .menu-toggle:focus-visible { outline: 2px solid var(--teal); outline-offset: 2px; }
        #hp-root .mobile-menu {
          display: none; position: absolute; top: 66px; left: 0; right: 0;
          background: rgba(255,255,255,.98); border-bottom: 1px solid var(--border);
          padding: 12px 24px 16px; box-shadow: var(--shadow-md); z-index: 99;
        }
        #hp-root .mobile-menu.open { display: block; }
        #hp-root .mobile-menu a, #hp-root .mobile-menu button {
          display: flex; width: 100%; padding: 12px 0; border: none; background: none;
          font-size: 15px; font-weight: 600; color: var(--text); text-align: left; cursor: pointer;
          border-bottom: 1px solid var(--border); font-family: 'DM Sans', sans-serif;
        }
        #hp-root .mobile-menu a:last-child, #hp-root .mobile-menu button:last-child { border-bottom: none; }
        @media(max-width:740px) {
          #hp-root .navlinks a.nav-link { display: none; }
          #hp-root .menu-toggle { display: inline-flex; }
        }

        /* ── HERO ── */
        #hp-root .hero { background: var(--brand-dark); color: #fff; position: relative; overflow: hidden; }
        #hp-root .hero::before {
          content: ""; position: absolute; inset: 0;
          background-image: radial-gradient(circle, rgba(255,255,255,.055) 1px, transparent 1px);
          background-size: 30px 30px; pointer-events: none;
        }
        #hp-root .hero::after {
          content: ""; position: absolute; right: -180px; bottom: -180px;
          width: 520px; height: 520px; border-radius: 50%;
          background: radial-gradient(circle, rgba(4,120,87,.45) 0%, transparent 70%);
          pointer-events: none;
        }
        #hp-root .hero-inner {
          position: relative; z-index: 2; padding: 28px 24px 64px;
          display: grid; grid-template-columns: minmax(0, 1fr) minmax(280px, 420px); gap: 48px;
          align-items: start; max-width: 1100px; margin: 0 auto;
        }
        #hp-root .hero-side { display: flex; flex-direction: column; gap: 22px; width: 100%; justify-self: end; }
        @media(max-width:960px) {
          #hp-root .hero-inner { grid-template-columns: 1fr; gap: 40px; }
          #hp-root .hero-mockup, #hp-root .hero-side { max-width: 480px; width: 100%; margin: 0 auto; justify-self: center; }
        }
        @media(max-width:768px) { #hp-root .hero-inner { padding: 32px 20px 56px; } }
        #hp-root .hero-badge {
          display: inline-flex; align-items: center; gap: 8px;
          background: rgba(255,255,255,.09); border: 1px solid rgba(255,255,255,.16);
          color: #6EE7B7; font-family: 'DM Sans', sans-serif; font-size: 11.5px;
          font-weight: 700; letter-spacing: .13em; text-transform: uppercase;
          padding: 6px 15px; border-radius: 100px; margin-bottom: 28px; backdrop-filter: blur(4px);
        }
        #hp-root .hero-badge .live-dot { width: 7px; height: 7px; border-radius: 50%; background: #34D399; box-shadow: 0 0 7px #34D399; flex-shrink: 0; }
        #hp-root .hero h1 { font-family: 'DM Sans', sans-serif; font-size: clamp(36px, 5.2vw, 60px); line-height: 1.08; font-weight: 800; letter-spacing: -.03em; color: #fff; max-width: 16ch; }
        #hp-root .hero h1 .hero-hi { display: block; }
        #hp-root .hero-sub { margin: 26px 0 36px; font-size: 17px; color: #A7C4BA; max-width: 52ch; line-height: 1.75; }
        #hp-root .hero-actions { display: flex; gap: 12px; flex-wrap: wrap; align-items: center; }
        #hp-root .hero-app { display: flex; align-items: center; gap: 10px; margin-top: 18px; }
        #hp-root .hero-app-label { font-size: 12px; color: rgba(255,255,255,.6); white-space: nowrap; }
        #hp-root .hero-app img { height: 48px; display: inline-block; border: none; background: none; vertical-align: middle; }
        #hp-root .hero-social { display: flex; align-items: center; gap: 7px; margin-top: 14px; font-size: 13px; color: rgba(255,255,255,.8); }
        #hp-root .hero-social i { color: #6EE7B7; font-size: 15px; }
        #hp-root .hero-note { margin-top: 20px; font-size: 13px; color: #5A8A7C; display: flex; align-items: center; gap: 6px; }
        #hp-root .hero-stats { display: flex; flex-wrap: wrap; gap: 0; margin-top: 52px; border-top: 1px solid rgba(255,255,255,.1); }
        #hp-root .hstat { flex: 1; min-width: 140px; padding-top: 26px; padding-right: 28px; }
        #hp-root .hstat + .hstat { padding-left: 28px; border-left: 1px solid rgba(255,255,255,.08); }
        @media(max-width:640px) { #hp-root .hstat + .hstat { border-left: none; padding-left: 0; } }
        #hp-root .hstat .val { font-family: 'DM Sans', sans-serif; font-size: 32px; font-weight: 800; color: #fff; letter-spacing: -.03em; line-height: 1; }
        #hp-root .hstat .val .accent { color: #6EE7B7; }
        #hp-root .hstat .label { font-size: 13px; color: #6B9B8E; margin-top: 7px; line-height: 1.45; max-width: 20ch; }

        /* ── HERO MOCKUP ── */
        #hp-root .hero-mockup {
          background: rgba(255,255,255,.08); border: 1px solid rgba(255,255,255,.14);
          border-radius: 18px; overflow: hidden;
          backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
          box-shadow: 0 8px 32px rgba(0,0,0,.25);
          width: 100%; max-width: 420px; justify-self: end;
        }
        #hp-root .mock-titlebar { display: flex; align-items: center; gap: 8px; padding: 14px 18px; border-bottom: 1px solid rgba(255,255,255,.1); background: rgba(0,0,0,.15); }
        #hp-root .mock-dot { width: 10px; height: 10px; border-radius: 50%; background: rgba(255,255,255,.18); }
        #hp-root .mock-url-bar { flex: 1; background: rgba(255,255,255,.08); border-radius: 6px; padding: 5px 12px; font-size: 11.5px; color: rgba(255,255,255,.4); font-family: 'DM Sans', sans-serif; margin-left: 4px; }
        #hp-root .mock-body { padding: 22px 20px 24px; }
        #hp-root .mock-prog-label { font-size: 10.5px; font-family: 'DM Sans', sans-serif; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: #5EEAD4; margin-bottom: 14px; }
        #hp-root .mock-score-row { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 10px; margin-bottom: 20px; }
        #hp-root .mock-stat-card { background: rgba(255,255,255,.07); border: 1px solid rgba(255,255,255,.1); border-radius: 10px; padding: 12px 10px; text-align: center; }
        #hp-root .mock-stat-val { font-family: 'DM Sans', sans-serif; font-size: 22px; font-weight: 800; line-height: 1; color: #fff; }
        #hp-root .mock-stat-val.green  { color: #6EE7B7; }
        #hp-root .mock-stat-val.yellow { color: #FCD34D; }
        #hp-root .mock-stat-val.teal   { color: #7DD3FC; }
        #hp-root .mock-stat-lbl { font-size: 10.5px; color: rgba(255,255,255,.45); margin-top: 5px; font-family: 'DM Sans', sans-serif; font-weight: 600; text-transform: uppercase; letter-spacing: .06em; }
        #hp-root .mock-progress-wrap { margin-bottom: 20px; }
        #hp-root .mock-progress-head { display: flex; justify-content: space-between; font-size: 11.5px; color: rgba(255,255,255,.5); margin-bottom: 7px; font-family: 'DM Sans', sans-serif; }
        #hp-root .mock-bar-track { height: 6px; background: rgba(255,255,255,.1); border-radius: 10px; overflow: hidden; }
        #hp-root .mock-bar-fill { height: 100%; background: linear-gradient(90deg, #059669, #6EE7B7); border-radius: 10px; width: 72%; }
        #hp-root .mock-gaps-title { font-size: 10.5px; font-family: 'DM Sans', sans-serif; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: rgba(255,255,255,.4); margin-bottom: 10px; }
        #hp-root .mock-gap-item { display: flex; align-items: center; gap: 9px; padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,.06); font-size: 12.5px; color: rgba(255,255,255,.75); }
        #hp-root .mock-gap-item:last-child { border-bottom: none; }
        #hp-root .mock-sev { font-size: 9.5px; font-family: 'DM Sans', sans-serif; font-weight: 700; letter-spacing: .04em; text-transform: uppercase; padding: 2px 7px; border-radius: 4px; flex-shrink: 0; }
        #hp-root .mock-sev.high { background: rgba(239,68,68,.25); color: #FCA5A5; }
        #hp-root .mock-sev.med  { background: rgba(245,158,11,.2);  color: #FCD34D; }
        #hp-root .mock-sev.low  { background: rgba(6,95,70,.4);     color: #6EE7B7; }

        /* ── HERO VIDEO (YouTube) ── */
        #hp-root .hero-video {
          background: rgba(255,255,255,.08); border: 1px solid rgba(255,255,255,.14);
          border-radius: 18px; overflow: hidden;
          backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
          box-shadow: 0 8px 32px rgba(0,0,0,.25);
          width: 100%; max-width: 520px; justify-self: end;
        }
        #hp-root .hero-video-cap {
          padding: 12px 16px; border-bottom: 1px solid rgba(255,255,255,.1);
          background: rgba(0,0,0,.15);
          font-family: 'DM Sans', sans-serif; font-size: 11.5px; font-weight: 700;
          letter-spacing: .08em; text-transform: uppercase; color: #5EEAD4;
          display: flex; align-items: center; gap: 8px;
        }
        #hp-root .hero-video-cap i { font-size: 16px; }
        #hp-root .hero-video-inner { position: relative; width: 100%; padding-bottom: 56.25%; height: 0; background: #000; }
        #hp-root .hero-video-inner iframe {
          position: absolute; inset: 0; width: 100%; height: 100%; border: 0;
        }

        /* ── HERO BRAND FILM (muted background, desktop only) ── */
        #hp-root .hero-bg-video {
          position: absolute; inset: 0; width: 100%; height: 100%;
          object-fit: cover; opacity: .38; pointer-events: none; z-index: 0;
        }
        #hp-root .hero-bg-shade {
          position: absolute; inset: 0; z-index: 1; pointer-events: none;
          background: linear-gradient(90deg, rgba(6,78,59,.92) 0%, rgba(6,78,59,.72) 55%, rgba(6,78,59,.55) 100%);
        }
        #hp-root .hero-link {
          color: #A7F3D0; font-weight: 600; font-size: 15px; text-decoration: none;
          padding: 10px 6px; display: inline-flex; align-items: center; gap: 6px;
          border-bottom: 1px solid rgba(167,243,208,.35);
        }
        #hp-root .hero-link:hover { color: #fff; border-bottom-color: #fff; }

        /* ── FOUNDER STORY ── */
        #hp-root .story { background: var(--white); }
        #hp-root .story-grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 520px); gap: 56px; align-items: center; }
        @media(max-width:900px) { #hp-root .story-grid { grid-template-columns: 1fr; gap: 36px; } }
        #hp-root .story-text h2 { font-family: 'DM Sans', sans-serif; font-size: clamp(28px, 4vw, 40px); line-height: 1.12; font-weight: 800; letter-spacing: -.02em; color: var(--text); margin: 12px 0 18px; }
        #hp-root .story-text p { font-size: 17px; line-height: 1.75; color: var(--muted); margin-bottom: 14px; max-width: 52ch; }
        #hp-root .story-sign { display: flex; align-items: center; gap: 14px; margin-top: 26px; }
        #hp-root .story-photo { width: 64px; height: 64px; border-radius: 50%; object-fit: cover; border: 2px solid var(--brand-light); flex-shrink: 0; }
        #hp-root .story-photo-ph { background: var(--brand); color: #fff; display: flex; align-items: center; justify-content: center; font-family: 'DM Sans', sans-serif; font-weight: 800; font-size: 20px; }
        #hp-root .story-name { font-family: 'DM Sans', sans-serif; font-weight: 800; font-size: 16px; color: var(--text); }
        #hp-root .story-role { font-size: 13.5px; color: var(--muted); margin-top: 2px; }
        #hp-root .story .hero-video { justify-self: stretch; max-width: none; }

        /* ── TRUST BAR ── */
        #hp-root .trust-bar { background: var(--surface); border-bottom: 1px solid var(--border); padding: 16px 0; }
        #hp-root .trust-bar .wrap { display: flex; align-items: center; gap: 28px; flex-wrap: wrap; justify-content: center; }
        #hp-root .trust-item { display: flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 500; color: var(--muted); white-space: nowrap; }
        #hp-root .trust-item i { color: var(--brand); font-size: 16px; }
        #hp-root .trust-sep { width: 1px; height: 18px; background: var(--border); }
        @media(max-width:680px) { #hp-root .trust-sep { display: none; } }

        /* ── SECTION SHELL ── */
        #hp-root section { padding: 88px 0; }
        @media(max-width:768px) { #hp-root section { padding: 64px 0; } }
        #hp-root section.hero { padding: 0; }

        /* ── FEATURES ── */
        #hp-root .features { background: var(--surface); }
        #hp-root .fgrid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
        @media(max-width:860px) { #hp-root .fgrid { grid-template-columns: repeat(2, 1fr); } }
        @media(max-width:540px) { #hp-root .fgrid { grid-template-columns: 1fr; } }
        #hp-root .fcard { background: var(--white); border: 1px solid var(--border); border-radius: 14px; padding: 28px; transition: border-color .2s, box-shadow .2s cubic-bezier(0.175, 0.885, 0.32, 1.1); cursor: default; }
        #hp-root .fcard:hover { border-color: var(--brand-light); box-shadow: var(--shadow-md); }
        #hp-root .fcard .ic { width: 46px; height: 46px; border-radius: 12px; background: var(--brand-bg); color: var(--brand); display: flex; align-items: center; justify-content: center; font-size: 22px; margin-bottom: 18px; }
        #hp-root .fcard h3 { font-family: 'DM Sans', sans-serif; font-size: 16.5px; font-weight: 700; color: var(--text); margin-bottom: 9px; }
        #hp-root .fcard p { font-size: 14.5px; color: var(--muted); line-height: 1.7; }

        /* ── HOW IT WORKS ── */
        #hp-root .how { background: var(--white); }
        #hp-root .steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 48px; }
        @media(max-width:700px) { #hp-root .steps { grid-template-columns: 1fr; gap: 0; } }
        #hp-root .step { display: flex; flex-direction: column; align-items: flex-start; }
        @media(max-width:700px) { #hp-root .step { padding: 24px 0; border-top: 1px solid var(--border); } }
        #hp-root .step-num { width: 48px; height: 48px; border-radius: 14px; background: var(--brand); color: #fff; font-family: 'DM Sans', sans-serif; font-weight: 800; font-size: 20px; display: flex; align-items: center; justify-content: center; margin-bottom: 22px; flex-shrink: 0; }
        #hp-root .step-num.s2 { background: var(--teal); }
        #hp-root .step-num.s3 { background: var(--amber); }
        #hp-root .step h3 { font-family: 'DM Sans', sans-serif; font-size: 18px; font-weight: 700; color: var(--text); margin-bottom: 10px; }
        #hp-root .step p { font-size: 14.5px; color: var(--muted); line-height: 1.75; }

        /* ── DELIVERABLES BAND ── */
        #hp-root .band { background: var(--brand-dark); color: #fff; }
        #hp-root .bgrid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
        @media(max-width:760px) { #hp-root .bgrid { grid-template-columns: 1fr; } }
        #hp-root .bcard { background: rgba(255,255,255,.07); border: 1px solid rgba(255,255,255,.11); border-radius: 14px; padding: 28px; transition: background .2s, border-color .2s; cursor: default; }
        #hp-root .bcard:hover { background: rgba(255,255,255,.11); border-color: rgba(255,255,255,.2); }
        #hp-root .bcard .ic { width: 46px; height: 46px; border-radius: 12px; background: rgba(110,231,183,.12); color: #6EE7B7; display: flex; align-items: center; justify-content: center; font-size: 22px; margin-bottom: 18px; }
        #hp-root .bcard h3 { font-family: 'DM Sans', sans-serif; font-size: 16.5px; font-weight: 700; color: #fff; margin-bottom: 10px; display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
        #hp-root .bcard p { font-size: 14px; color: #A7C4BA; line-height: 1.7; }

        /* ── TEAM / FOUNDER ── */
        #hp-root .team { background: var(--white); }
        #hp-root .person { border: 1px solid var(--border); border-radius: 14px; margin-bottom: 12px; overflow: hidden; background: var(--white); transition: border-color .15s, box-shadow .15s; }
        #hp-root .person:hover { border-color: var(--brand-light); }
        #hp-root .person.open { border-color: var(--brand-light); box-shadow: var(--shadow-sm); }
        #hp-root .person-head { display: flex; align-items: center; gap: 16px; padding: 20px 24px; cursor: pointer; user-select: none; transition: background .15s; background: none; border: none; width: 100%; text-align: left; font-family: inherit; font-size: inherit; color: inherit; }
        #hp-root .person-head:hover { background: var(--surface); }
        #hp-root .person-head:focus-visible { outline: 2px solid var(--teal); outline-offset: 2px; }
        #hp-root .person-av { width: 52px; height: 52px; border-radius: 12px; background: var(--brand-bg); color: var(--brand); font-family: 'DM Sans', sans-serif; font-size: 17px; font-weight: 800; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
        #hp-root .person-info { flex: 1; min-width: 0; }
        #hp-root .person-info h3 { font-family: 'DM Sans', sans-serif; font-size: 17px; font-weight: 700; color: var(--text); line-height: 1.3; }
        #hp-root .person-info .role { font-size: 13.5px; color: var(--muted); margin-top: 3px; }
        @media(max-width:560px) { #hp-root .person-info .role { display: none; } }
        #hp-root .p-caret { color: var(--subtle); font-size: 18px; transition: transform .25s ease; flex-shrink: 0; }
        #hp-root .person.open .p-caret { transform: rotate(180deg); }
        #hp-root .person-body { max-height: 0; overflow: hidden; transition: max-height .35s ease; }
        #hp-root .person.open .person-body { max-height: 1000px; }
        #hp-root .person-body .inner { padding: 4px 24px 28px; border-top: 1px solid var(--border); }
        #hp-root .person-body p { color: var(--muted); font-size: 14.5px; line-height: 1.75; margin-top: 16px; max-width: 74ch; }
        #hp-root .meta-line { font-size: 13px !important; margin-top: 10px !important; }
        #hp-root .meta-line b { color: var(--text); }
        #hp-root .founder-links { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 14px !important; }
        #hp-root .founder-links a {
          display: inline-flex; align-items: center; gap: 6px;
          font-size: 13px; font-weight: 600; color: var(--brand-mid);
        }
        #hp-root .founder-links a:hover { color: var(--brand-dark); text-decoration: underline; }
        #hp-root .hosp-chips { display: flex; flex-wrap: wrap; gap: 7px; margin-top: 14px; }
        #hp-root .hosp-chips span { font-size: 12px; background: var(--surface); border: 1px solid var(--border); color: var(--text); padding: 5px 12px; border-radius: 7px; font-weight: 500; }

        /* ── PROGRAMMES ── */
        #hp-root .progs { background: var(--brand-dark); color: #fff; }
        #hp-root .pgrid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }
        @media(max-width:860px) { #hp-root .pgrid { grid-template-columns: repeat(2, 1fr); } }
        @media(max-width:540px) { #hp-root .pgrid { grid-template-columns: 1fr; } }
        #hp-root .pcard { background: rgba(255,255,255,.07); border: 1px solid rgba(255,255,255,.11); border-radius: 12px; padding: 22px; transition: background .2s, border-color .2s; cursor: default; }
        #hp-root .pcard:hover { background: rgba(255,255,255,.11); border-color: rgba(110,231,183,.25); }
        #hp-root .pcard .prog-type { display: flex; align-items: center; gap: 6px; font-size: 11.5px; font-family: 'DM Sans', sans-serif; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; color: #5EEAD4; margin-bottom: 10px; }
        #hp-root .pcard h4 { font-family: 'DM Sans', sans-serif; font-size: 15.5px; font-weight: 700; color: #E2F5EE; margin-bottom: 8px; }
        #hp-root .pcard p { font-size: 13.5px; color: #7FA898; line-height: 1.65; }
        #hp-root .pcard .validity { margin-top: 13px; display: flex; align-items: center; gap: 5px; font-size: 11.5px; font-family: 'DM Sans', sans-serif; font-weight: 600; color: #6EE7B7; }
        #hp-root .prog-note { margin-top: 26px; font-size: 13.5px; color: #6B9B8E; border-left: 3px solid rgba(110,231,183,.35); padding-left: 16px; line-height: 1.65; }

        /* ── PRICING ── */
        #hp-root .pricing { background: var(--white); }
        #hp-root .pricing-card { max-width: 900px; margin: 0 auto; display: grid; grid-template-columns: 1fr 1fr; border: 2px solid var(--brand); border-radius: 20px; overflow: hidden; box-shadow: var(--shadow-lg); }
        @media(max-width:620px) { #hp-root .pricing-card { grid-template-columns: 1fr; } }
        #hp-root .pricing-left { background: var(--brand); color: #fff; padding: 46px 42px; display: flex; flex-direction: column; }
        #hp-root .pricing-amt { font-family: 'DM Sans', sans-serif; font-size: 60px; font-weight: 800; color: #fff; line-height: 1; letter-spacing: -.04em; }
        #hp-root .pricing-amt small { font-size: 20px; font-weight: 500; color: #A7F3D0; letter-spacing: 0; }
        #hp-root .pricing-vs { margin-top: 16px; font-size: 13.5px; color: #A7F3D0; line-height: 1.65; }
        #hp-root .pricing-vs b { color: #FCD34D; }
        #hp-root .pricing-vs .caveat { font-size: 11.5px; color: rgba(255,255,255,.35); display: block; margin-top: 4px; }
        #hp-root .pricing-cta { margin-top: auto; padding-top: 36px; }
        #hp-root .pricing-cta .btn { width: 100%; justify-content: center; }
        #hp-root .pricing-disclaimer { font-size: 12px; color: rgba(255,255,255,.4); margin-top: 12px; line-height: 1.5; }
        #hp-root .pricing-right { background: var(--white); padding: 46px 42px; }
        #hp-root .pricing-right h3 { font-family: 'DM Sans', sans-serif; font-size: 12px; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); margin-bottom: 22px; }
        #hp-root .pricing-right ul { list-style: none; }
        #hp-root .pricing-right li { display: flex; align-items: flex-start; gap: 11px; font-size: 14.5px; color: var(--text); padding: 11px 0; border-bottom: 1px solid var(--border); }
        #hp-root .pricing-right li:last-child { border-bottom: none; }
        #hp-root .pricing-right li i { color: var(--brand); font-size: 17px; flex-shrink: 0; margin-top: 1px; }

        /* ── MK TECH ── */
        #hp-root .mktech { background: var(--surface); }
        #hp-root .tier-label { font-family: 'DM Sans', sans-serif; font-size: 11.5px; font-weight: 700; letter-spacing: .15em; text-transform: uppercase; color: var(--subtle); margin-bottom: 16px; margin-top: 34px; }
        #hp-root .mgrid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }
        @media(max-width:860px) { #hp-root .mgrid { grid-template-columns: repeat(2, 1fr); } }
        @media(max-width:480px) { #hp-root .mgrid { grid-template-columns: 1fr; } }
        #hp-root .mcard { background: var(--white); border: 1px solid var(--border); border-radius: 12px; padding: 22px; position: relative; transition: border-color .2s, box-shadow .2s; }
        #hp-root .mcard:hover { border-color: var(--brand-light); box-shadow: var(--shadow-sm); }
        #hp-root .mcard.soon { background: var(--surface); border-style: dashed; }
        #hp-root .mcard .ic { width: 40px; height: 40px; border-radius: 10px; background: var(--brand-bg); color: var(--brand); display: flex; align-items: center; justify-content: center; font-size: 20px; margin-bottom: 14px; }
        #hp-root .mcard h4 { font-family: 'DM Sans', sans-serif; font-size: 15px; font-weight: 700; color: var(--text); margin-bottom: 7px; }
        #hp-root .mcard p { font-size: 13px; color: var(--muted); line-height: 1.65; }
        #hp-root .mcard .soon-badge { position: absolute; top: 14px; right: 14px; }
        #hp-root .waitlist-btn { display: inline-flex; align-items: center; gap: 6px; font-size: 12.5px; font-family: 'DM Sans', sans-serif; font-weight: 700; color: var(--brand); margin-top: 12px; cursor: pointer; padding: 0; background: none; border: none; transition: color .15s; }
        #hp-root .waitlist-btn:hover { color: var(--brand-dark); }
        #hp-root .waitlist-btn:focus-visible { outline: 2px solid var(--teal); outline-offset: 2px; border-radius: 4px; }

        /* ── FINAL CTA ── */
        #hp-root .final { background: var(--brand-dark); color: #fff; padding: 104px 0; text-align: center; }
        #hp-root .final h2 { font-family: 'DM Sans', sans-serif; font-size: clamp(30px, 4vw, 46px); font-weight: 800; line-height: 1.1; letter-spacing: -.03em; color: #fff; margin-top: 18px; }
        #hp-root .final h2 .hi { color: #6EE7B7; }
        #hp-root .final p { color: #A7C4BA; max-width: 54ch; margin: 20px auto 36px; font-size: 17px; line-height: 1.75; }
        #hp-root .contact-row { display: flex; gap: 52px; justify-content: center; flex-wrap: wrap; margin-top: 56px; border-top: 1px solid rgba(255,255,255,.1); padding-top: 38px; }
        #hp-root .contact-row .item .k { font-family: 'DM Sans', sans-serif; font-size: 11px; font-weight: 700; letter-spacing: .15em; text-transform: uppercase; color: #5EEAD4; }
        #hp-root .contact-row .item .v { font-size: 15px; color: #fff; margin-top: 7px; }

        /* ── FOOTER ── */
        #hp-root footer { background: var(--brand-dark); color: #4D7A70; border-top: 1px solid rgba(255,255,255,.07); padding: 28px 0; font-size: 13px; }
        #hp-root footer .wrap { display: flex; justify-content: space-between; flex-wrap: wrap; gap: 14px; align-items: center; }
        #hp-root footer .footer-links { display: flex; gap: 22px; }
        #hp-root footer a { transition: color .15s; }
        #hp-root footer a:hover { color: #fff; }
        #hp-root footer a:focus-visible { outline: 2px solid var(--teal); outline-offset: 2px; border-radius: 3px; }

        /* ── RESPONSIVE ── */
        @media(max-width:640px) {
          #hp-root .pricing-left, #hp-root .pricing-right { padding: 32px 28px; }
          #hp-root .hero-badge { font-size: 10.5px; }
        }

        /* ── REDUCED MOTION ── */
        @media(prefers-reduced-motion: reduce) {
          #hp-root *, #hp-root *::before, #hp-root *::after {
            transition-duration: .01ms !important;
            animation-duration: .01ms !important;
          }
        }

        /* ── ICON RESET ── */
        #hp-root .ti { font-style: normal; }

        /* ── REDESIGN v2 ── */
        #hp-root .btn-accent { background: #F59E0B; color: #1C1204; font-weight: 800; box-shadow: 0 6px 18px rgba(245,158,11,.35); white-space: normal; line-height: 1.3; justify-content: center; }
        #hp-root .btn-accent:hover { background: #FBBF24; }
        #hp-root .hero h1 { max-width: 14ch; }
        #hp-root .hero-fine { margin-top: 18px; font-size: 14px; color: #B7D6CA; }
        /* Hero: three short points fill the space under the buttons */
        #hp-root .hero-copy { display: flex; flex-direction: column; align-self: stretch; }
        #hp-root .hero-copy > .hero-badge { align-self: flex-start; }
        #hp-root .hero-points { list-style: none; margin: auto 0 0; padding: 32px 0 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }
        #hp-root .hero-point { display: flex; flex-direction: column; gap: 10px; background: rgba(255,255,255,.07); border: 1px solid rgba(255,255,255,.14); border-radius: 16px; padding: 22px 18px; backdrop-filter: blur(4px); }
        #hp-root .hero-point i { width: 44px; height: 44px; border-radius: 12px; background: rgba(110,231,183,.14); display: flex; align-items: center; justify-content: center; font-size: 24px; color: #6EE7B7; line-height: 1; flex-shrink: 0; }
        #hp-root .hero-point span { font-family: 'DM Sans', sans-serif; font-size: 16px; font-weight: 700; color: #fff; line-height: 1.35; }
        @media(max-width:960px) { #hp-root .hero-points { padding-top: 28px; } }
        @media(max-width:560px) {
          #hp-root .hero-points { grid-template-columns: 1fr; gap: 10px; }
          #hp-root .hero-point { flex-direction: row; align-items: center; gap: 12px; padding: 14px 16px; }
          #hp-root .hero-point i { width: 38px; height: 38px; font-size: 21px; }
        }
        #hp-root .dash { background: #fff; color: var(--text); border: 1px solid #D6E6DD; border-radius: 20px; box-shadow: 0 24px 60px rgba(0,0,0,.28); overflow: hidden; }
        #hp-root .dash-top { display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 15px 20px; border-bottom: 1px solid #E3EEE8; background: #F8FBF9; font-family: 'DM Sans', sans-serif; font-weight: 800; font-size: 15px; }
        #hp-root .dash-tag { font-size: 12px; font-weight: 700; color: #4B6259; background: #E9F3EE; padding: 5px 10px; border-radius: 99px; white-space: nowrap; }
        #hp-root .dash-body { padding: 20px; display: flex; flex-direction: column; gap: 10px; }
        #hp-root .dash-cap { font-family: 'DM Sans', sans-serif; font-size: 12px; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: #4B6259; }
        #hp-root .dash-row { display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 12px 14px; border: 1px solid #E3EEE8; border-radius: 12px; }
        #hp-root .dash-row.bad { border-color: #FBD9D9; background: #FFF8F8; }
        #hp-root .dash-row b { display: block; font-size: 15px; }
        #hp-root .dash-row small { display: block; font-size: 13px; color: #4B6259; margin-top: 2px; }
        #hp-root .dash-st { font-family: 'DM Sans', sans-serif; font-weight: 800; font-size: 14px; white-space: nowrap; }
        #hp-root .dash-st.ok { color: #047857; } #hp-root .dash-st.mid { color: #B45309; } #hp-root .dash-st.no { color: #B91C1C; }
        #hp-root .dash-note { font-size: 13px; color: #4B6259; line-height: 1.5; margin-top: 4px; }
        #hp-root .check { background: var(--brand-bg); padding: 88px 0; }
        #hp-root .check-grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 480px); gap: 56px; align-items: center; }
        @media(max-width:860px) { #hp-root .check-grid { grid-template-columns: 1fr; gap: 36px; } }
        #hp-root .dashsec .check-grid { align-items: start; }
        #hp-root .dashsec .check-grid > div:first-child { padding-top: 28px; }
        @media(max-width:860px) { #hp-root .dashsec .check-grid > div:first-child { padding-top: 0; } }
        #hp-root .check h2 { font-family: 'DM Sans', sans-serif; font-size: clamp(28px, 4vw, 40px); line-height: 1.1; font-weight: 800; letter-spacing: -.03em; color: var(--brand-dark); margin: 12px 0 16px; }
        #hp-root .check p { font-size: 17px; line-height: 1.65; color: #3F574D; margin-bottom: 26px; max-width: 48ch; }
        #hp-root .check-card { background: #fff; border: 1px solid #D6E6DD; border-radius: 20px; padding: 26px; box-shadow: var(--shadow-lg); display: flex; flex-direction: column; gap: 10px; }
        #hp-root .check-card-top { display: flex; justify-content: space-between; align-items: center; font-family: 'DM Sans', sans-serif; font-size: 17px; }
        #hp-root .check-score { font-family: 'DM Sans', sans-serif; font-size: 54px; font-weight: 800; color: var(--brand-dark); letter-spacing: -.03em; line-height: 1.1; }
        #hp-root .check-score small { font-size: 19px; font-weight: 700; color: #4B6259; letter-spacing: 0; }
        #hp-root .check-gap { padding: 11px 14px; border: 1px solid #E3EEE8; border-radius: 10px; }
        #hp-root .check-gap b { display: block; font-size: 15px; }
        #hp-root .check-gap small { display: block; font-size: 13.5px; color: #4B6259; margin-top: 2px; line-height: 1.5; }
        #hp-root .pricing-per { margin-top: 6px; font-size: 14.5px; color: #B7D6CA; }
        #hp-root .dash-title { display: inline-flex; align-items: center; gap: 9px; font-size: 17px; }
        #hp-root .dash-title i { color: #0F9D74; font-size: 21px; }
        #hp-root .dash-hero { display: flex; align-items: center; gap: 22px; flex-wrap: wrap; padding-bottom: 14px; border-bottom: 1px solid #E3EEE8; }
        #hp-root .dash-ring { position: relative; width: 150px; height: 150px; flex-shrink: 0; }
        #hp-root .dash-ring-n { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; font-family: 'DM Sans', sans-serif; }
        #hp-root .dash-ring-n b { font-size: 38px; font-weight: 800; letter-spacing: -.03em; color: #10241D; line-height: 1; }
        #hp-root .dash-ring-n small { font-size: 13px; color: #4B6259; margin-top: 4px; }
        #hp-root .dash-rules { flex: 1 1 170px; display: flex; flex-direction: column; gap: 9px; font-size: 15px; }
        #hp-root .dash-verdict { display: flex; justify-content: space-between; align-items: center; font-weight: 600; color: #3F574D; }
        #hp-root .dash-verdict b { font-family: 'DM Sans', sans-serif; font-size: 13px; font-weight: 800; letter-spacing: .06em; color: #92400E; background: #FEF3C7; padding: 4px 11px; border-radius: 99px; }
        #hp-root .dash-rule { display: flex; align-items: center; gap: 10px; color: #1E293B; }
        #hp-root .dash-rule i { font-style: normal; font-weight: 800; width: 22px; height: 22px; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; font-size: 12px; flex-shrink: 0; }
        #hp-root .dash-rule.ok i { color: #047857; background: #D1FAE5; }
        #hp-root .dash-rule.no i { color: #B91C1C; background: #FEE2E2; }
        #hp-root .dash-pillars { display: flex; flex-wrap: wrap; gap: 8px; padding: 14px 0; border-bottom: 1px solid #E3EEE8; }
        #hp-root .dash-pillars span { font-size: 12.5px; font-weight: 700; padding: 5px 11px; border-radius: 99px; }
        #hp-root .dash-pillars .mid { color: #92400E; background: #FEF3C7; }
        #hp-root .dash-pillars .no { color: #B91C1C; background: #FEE2E2; }
        #hp-root .dash-chhead { display: flex; justify-content: space-between; align-items: center; margin-top: 6px; font-family: 'DM Sans', sans-serif; font-size: 15px; }
        #hp-root .dash-chhead button { background: none; border: none; color: #047857; font-weight: 700; font-size: 14px; cursor: pointer; font-family: inherit; }
        #hp-root .dash-chhead button:hover { text-decoration: underline; }
        #hp-root .dash-bar { display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr) 58px; align-items: center; gap: 12px; font-size: 14px; color: #3F574D; }
        #hp-root .dash-bar div { height: 8px; background: #E3EEE8; border-radius: 99px; overflow: hidden; }
        #hp-root .dash-bar i { display: block; height: 100%; background: #0F9D74; border-radius: 99px; }
        #hp-root .dash-bar i.amb { background: #F5A623; }
        #hp-root .dash-bar em { font-style: normal; font-weight: 800; text-align: right; color: #10241D; }
        #hp-root .dash-bar em small { font-size: 12px; margin-left: 5px; color: #B91C1C; }
        #hp-root .dash-bar em small.ok { color: #047857; }
        #hp-root .dash-bar i.red { background: #DC2626; }
        #hp-root .vidcard { display: inline-flex; align-items: center; gap: 16px; margin-top: 28px; padding: 14px 22px 14px 14px; border-radius: 16px; background: #064E3B; color: #fff; text-decoration: none; box-shadow: 0 10px 28px rgba(6,78,59,.22); transition: transform .15s, box-shadow .15s; }
        #hp-root .vidcard:hover { transform: translateY(-2px); box-shadow: 0 14px 32px rgba(6,78,59,.3); }
        #hp-root .vidcard-play { width: 52px; height: 52px; border-radius: 50%; background: #F59E0B; color: #1C1204; display: inline-flex; align-items: center; justify-content: center; font-size: 22px; flex-shrink: 0; }
        #hp-root .vidcard-txt { display: flex; flex-direction: column; gap: 2px; text-align: left; }
        #hp-root .vidcard-txt b { font-family: 'DM Sans', sans-serif; font-size: 16px; font-weight: 800; }
        #hp-root .vidcard-txt small { font-size: 13px; color: #A7F3D0; }
        #hp-root .dash-cta { margin-top: 8px; width: 100%; display: flex; align-items: center; justify-content: center; gap: 9px; padding: 14px; border: none; border-radius: 12px; background: #E6F5EE; color: #065F46; font-weight: 800; font-size: 15px; font-family: 'DM Sans', sans-serif; cursor: pointer; }
        #hp-root .dash-cta:hover { background: #D5EEE2; }
        #hp-root .dashsec { background: #fff; padding: 88px 0; }
        #hp-root .dashsec h2 { font-family: 'DM Sans', sans-serif; font-size: clamp(28px, 4vw, 40px); line-height: 1.1; font-weight: 800; letter-spacing: -.03em; color: var(--brand-dark); margin: 12px 0 16px; }
        #hp-root .dashsec p { font-size: 17px; line-height: 1.65; color: #3F574D; max-width: 48ch; }
        #hp-root .dashsec .dash { box-shadow: 0 18px 44px rgba(6,78,59,.14); }
        #hp-root .dashsec .dash-note { font-size: 13px; line-height: 1.5; color: #4B6259; max-width: none; margin-top: 4px; }
              /* Dashboard: left column fills the height of the card */
        #hp-root .dashsec .check-grid { align-items: stretch; grid-template-columns: minmax(0, 1fr) minmax(0, 460px); }
        #hp-root .dashsec .check-grid > div:first-child { display: flex; flex-direction: column; padding-top: 0; }
        #hp-root .dashsec h2 { font-size: clamp(30px, 4.2vw, 44px); }
        #hp-root .pillpts { flex: 1; display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 26px; }
        #hp-root .pillpt { background: var(--surface); border: 1px solid var(--border); border-radius: 14px; padding: 18px; display: flex; flex-direction: column; justify-content: center; gap: 7px; }
        #hp-root .pillpt i { font-size: 24px; color: var(--brand); }
        #hp-root .pillpt b { font-family: 'DM Sans', sans-serif; font-size: 16px; color: var(--text); }
        #hp-root .pillpt small { font-size: 14px; line-height: 1.55; color: var(--muted); }
        #hp-root .dashsec .vidcard { margin-top: 16px; display: flex; }
        @media(max-width:860px) { #hp-root .dashsec .check-grid { grid-template-columns: 1fr; } }
        @media(max-width:480px) { #hp-root .pillpts { grid-template-columns: 1fr; } }
              /* Preview style */
        #hp-root .sec-head { max-width: 780px; }
        #hp-root .sec-head p { max-width: 58ch; }
        #hp-root .sec-head.center p { margin-left: auto; margin-right: auto; }
        #hp-root h2 { text-wrap: balance; }
        #hp-root .eyebrow:not(.on-dark) { color: #047857; }
        #hp-root h1, #hp-root h2, #hp-root h3, #hp-root h4 { font-family: 'DM Sans', sans-serif; letter-spacing: -.025em; }
        #hp-root .sec-head h2, #hp-root .check h2, #hp-root .dashsec h2 { font-weight: 700; color: #102F2C; }
        #hp-root .si, #hp-root .sec-head h2 .si { font-family: 'Fraunces', Georgia, serif; font-style: italic; font-weight: 400; color: #047857; }
        #hp-root .hero .si, #hp-root .hero h1 em, #hp-root .progs .si { color: #6EE7B7; }
        #hp-root section { padding: 96px 0; }
        @media(max-width:768px) { #hp-root section { padding: 64px 0; } }
        #hp-root .how { background: #fff; }
        #hp-root .features { background: #EEF8F3; }
        #hp-root .check { background: #fff; }
        #hp-root .how-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 56px; align-items: center; }
        #hp-root .how-step { display: flex; gap: 14px; padding: 20px; border-radius: 12px; }
        #hp-root .how-step.on { background: #EEF8F3; }
        #hp-root .how-step i { font-size: 22px; color: #047857; margin-top: 2px; }
        #hp-root .how-step h3 { font-size: 17px; font-weight: 700; margin-bottom: 6px; color: #102F2C; }
        #hp-root .how-step p { font-size: 15px; line-height: 1.6; color: var(--muted); }
        #hp-root .sample { border: 1px solid #DCE9E3; border-radius: 16px; overflow: hidden; background: #fff; box-shadow: 0 18px 44px rgba(6,78,59,.09); }
        #hp-root .sample-top { display: flex; justify-content: space-between; align-items: center; padding: 16px 24px; background: #F5FAF8; border-bottom: 1px solid #DCE9E3; }
        #hp-root .sample-top b i { color: #047857; margin-right: 6px; }
        #hp-root .sample-body { padding: 24px; }
        #hp-root .sample-body h4 { font-size: 20px; color: #102F2C; margin-bottom: 10px; }
        #hp-root .sample-body p { font-size: 15px; line-height: 1.65; color: var(--muted); margin-bottom: 16px; }
        #hp-root .sample-body dl > div { display: flex; justify-content: space-between; gap: 16px; padding: 12px 0; border-top: 1px solid #E3EEE8; font-size: 14.5px; }
        #hp-root .sample-body dt { color: var(--muted); }
        #hp-root .sample-body dd { margin: 0; font-weight: 700; color: #102F2C; text-align: right; }
        #hp-root .fgrid { gap: 36px 32px; }
        #hp-root .fgrid .fcard { background: none; border: none; border-top: 1px solid #BFD9CE; border-radius: 0; padding: 22px 0 0; box-shadow: none; }
        #hp-root .fcard .ic { background: none; width: auto; height: auto; justify-content: flex-start; margin-bottom: 12px; }
        #hp-root .team { background: #fff; }
        #hp-root .who { display: grid; grid-template-columns: repeat(3, 1fr); gap: 32px; }
        #hp-root .who-col { border-top: 1px solid #BFD9CE; padding-top: 20px; }
        #hp-root .who-col.first { border-top: 2px solid #047857; }
        #hp-root .who-col span { font-size: 13px; font-weight: 700; color: #047857; }
        #hp-root .who-col h3 { font-size: 20px; margin: 8px 0 10px; color: #102F2C; }
        #hp-root .who-col p { font-size: 15px; line-height: 1.65; color: var(--muted); }
        #hp-root .who-col a { display: inline-block; margin-top: 12px; font-size: 14.5px; color: #047857; text-decoration: underline; }
        #hp-root .pricing { background: #063D32; color: #fff; }
        #hp-root .price-grid { display: grid; grid-template-columns: 1.2fr 1fr; gap: 56px; align-items: center; }
        #hp-root .price-left .eyebrow { color: #6EE7B7; }
        #hp-root .price-left h2 { font-size: clamp(30px, 4vw, 44px); margin: 12px 0 16px; color: #fff; }
        #hp-root .price-left p { font-size: 16px; line-height: 1.7; color: #CDE5DB; margin-bottom: 20px; }
        #hp-root .price-left ul { list-style: none; }
        #hp-root .price-left li { padding: 5px 0 5px 24px; position: relative; font-size: 15px; }
        #hp-root .price-left li::before { content: '✓'; position: absolute; left: 0; color: #6EE7B7; font-weight: 700; }
        #hp-root .price-right { border-left: 1px solid rgba(255,255,255,.18); display: flex; flex-direction: column; align-items: center; gap: 18px; padding: 32px 0; }
        #hp-root .price-amt { font-size: 56px; font-weight: 700; letter-spacing: -.04em; line-height: 1; }
        #hp-root .price-amt small { font-size: 17px; font-weight: 500; color: #CDE5DB; letter-spacing: 0; }
        #hp-root .btn-mint { background: #A7F3D0; color: #063D32; }
        #hp-root .btn-mint:hover { background: #6EE7B7; }
        #hp-root .price-right a { color: #fff; text-decoration: underline; font-size: 14.5px; }
        #hp-root .final { background: #EEF8F3; color: #102F2C; padding: 88px 0; }
        #hp-root .final .eyebrow.on-dark { color: #047857; }
        #hp-root .final h2 { color: #102F2C; }
        #hp-root .final p, #hp-root .final .hero-app-label { color: var(--muted); }
        #hp-root .contact-row { border-top-color: #CFE3DA; }
        #hp-root .contact-row .item .k { color: #047857; }
        #hp-root .contact-row .item .v { color: #102F2C; }
        #hp-root footer { background: #fff; color: #4B6259; border-top: 1px solid #DCE9E3; }
        #hp-root footer a:hover { color: #047857; }
        @media(max-width:860px) {
          #hp-root .how-grid, #hp-root .price-grid, #hp-root .who { grid-template-columns: 1fr; gap: 32px; }
          #hp-root .price-right { border-left: none; border-top: 1px solid rgba(255,255,255,.18); }
        }
              /* Header as in the preview: menu in the middle, actions on the right */
        #hp-root nav { height: 82px; }
        #hp-root .nav-right { flex: 1; justify-content: flex-end; gap: 14px; }
        #hp-root .navlinks { flex: 1; justify-content: center; gap: 8px; }
        #hp-root .navlinks a.nav-link { font-size: 15.5px; font-weight: 400; color: #102F2C; padding: 6px 12px; }
        #hp-root .nav-actions { display: flex; align-items: center; gap: 18px; }
        #hp-root .nav-signin { background: none; border: none; cursor: pointer; font-family: 'DM Sans', sans-serif; font-size: 15.5px; font-weight: 700; color: #102F2C; min-height: 44px; }
        #hp-root .nav-trial { background: #047857; font-size: 15.5px; border-radius: 9px; padding: 12px 20px; }
        @media(max-width:768px) { #hp-root nav { height: 66px; } #hp-root .navlinks { flex: 0; } #hp-root .nav-trial { display: none; } }
        /* Free check: left column fills the height of the card */
        #hp-root .check .check-grid { align-items: stretch; grid-template-columns: minmax(0, 1fr) minmax(0, 460px); }
        #hp-root .check .check-grid > div:first-child { display: flex; flex-direction: column; }
        #hp-root .check .check-card { margin: 0; display: flex; flex-direction: column; }
        #hp-root .check .check-gap { flex: 1; display: flex; flex-direction: column; justify-content: center; }
        #hp-root .check-cap { margin-top: 26px; font-size: 14px; font-weight: 700; color: #102F2C; }
        #hp-root .check-topics { flex: 1; list-style: none; display: grid; grid-template-columns: 1fr 1fr; grid-auto-rows: 1fr; gap: 10px; margin: 12px 0 18px; }
        #hp-root .check-topics li { display: flex; align-items: center; gap: 9px; padding: 10px 14px; border: 1px solid #DCE9E3; border-radius: 10px; background: #F5FAF8; font-size: 14.5px; color: #1E293B; }
        #hp-root .check-topics i { color: #047857; font-size: 18px; flex-shrink: 0; }
        #hp-root .check .check-grid .btn { justify-content: center; }
        @media(max-width:860px) { #hp-root .check .check-grid { grid-template-columns: 1fr; } }
        @media(max-width:480px) { #hp-root .check-topics { grid-template-columns: 1fr; } }
        #hp-root .contact-overlay { position: fixed; inset: 0; z-index: 2000; background: rgba(6,30,24,.6); display: flex; align-items: center; justify-content: center; padding: 16px; }
        #hp-root .contact-box { position: relative; width: 100%; max-width: 380px; background: #fff; border-radius: 16px; padding: 28px 24px 24px; text-align: center; color: #0F2A22; }
        #hp-root .contact-box h3 { margin: 0 0 8px; font-size: 1.25rem; color: #0F2A22; }
        #hp-root .contact-box .contact-email { margin: 0 0 18px; font-weight: 700; color: #047857; user-select: all; word-break: break-all; }
        #hp-root .contact-box .contact-btn { display: block; width: 100%; box-sizing: border-box; margin-top: 10px; padding: 12px; border-radius: 10px; font: inherit; font-weight: 700; cursor: pointer; text-decoration: none; border: 1px solid #047857; background: #047857; color: #fff; }
        #hp-root .contact-box .contact-btn.outline { background: #fff; color: #047857; }
        #hp-root .contact-box .contact-close { position: absolute; top: 8px; right: 12px; border: 0; background: none; font-size: 1.5rem; line-height: 1; cursor: pointer; color: #4B6259; }
      `}</style>

      {/* NAV */}
      <header id="hp-header">
        <div className="wrap" style={{position:"relative"}}>
          <nav>
            <a className="logo ff" href="#top">
              <div className="logo-mark">A</div>
              <span className="logo-name">Accred<b>Ready</b></span>
            </a>
            <div className="nav-right">
              <div className="navlinks">
                <a className="nav-link" href="#features">Features</a>
                <a className="nav-link" href="#how-it-works">How it works</a>
                <a className="nav-link" href="#about">About</a>
                <a className="nav-link" href="#pricing">Pricing</a>
              </div>
              <div className="nav-actions">
                <button type="button" className="nav-signin" onClick={()=>goToAuth("login")}>Sign in</button>
                <button type="button" className="btn btn-primary nav-trial" onClick={()=>goToAuth("signup")}>Start free trial</button>
              </div>
              <button type="button" className="menu-toggle" aria-label="Open menu" aria-expanded={menuOpen} onClick={()=>setMenuOpen(v=>!v)}>
                <i className={`ti ${menuOpen?"ti-x":"ti-menu-2"}`} aria-hidden="true"></i>
              </button>
            </div>
          </nav>
          <div className={`mobile-menu${menuOpen?" open":""}`}>
            <a href="#features" onClick={()=>setMenuOpen(false)}>Features</a>
            <a href="#how-it-works" onClick={()=>setMenuOpen(false)}>How it works</a>
            <a href="#about" onClick={()=>setMenuOpen(false)}>About</a>
            <a href="#pricing" onClick={()=>setMenuOpen(false)}>Pricing</a>
            <button type="button" onClick={()=>goToAuth("login")}>Sign In</button>
          </div>
        </div>
      </header>

      <span id="top"></span>

      {/* HERO */}
      <section className="hero" aria-label="AccredReady platform introduction">
        {showHeroFilm && (
          <video
            className="hero-bg-video"
            src="/accredready-hero-bg.mp4"
            poster="/accredready-hero-poster.jpg"
            autoPlay
            muted
            loop
            playsInline
            preload="none"
            aria-hidden="true"
            tabIndex={-1}
          />
        )}
        <div className="hero-bg-shade" aria-hidden="true"></div>
        <div className="hero-inner">
          <div className="hero-copy">
            <div className="hero-badge">
              <span className="live-dot" aria-hidden="true"></span>
              For Indian hospital quality teams
            </div>
            <h1>
              Know your NABH gaps{" "}
              <em className="hero-hi si">before the assessor does.</em>
            </h1>
            <p className="hero-sub">Score every objective element, find the gaps, assign corrective actions and keep your evidence in one place.</p>
            <div className="hero-actions">
              <button className="btn btn-accent btn-lg" onClick={onQuickCheck}>
                <i className="ti ti-clipboard-check" aria-hidden="true"></i> Check my hospital's readiness
              </button>
              <button className="btn btn-ghost-white btn-lg" onClick={()=>goToAuth("signup")}>
                Start 14-day free trial
              </button>
            </div>
            <p className="hero-fine">3-minute check · No sign-up needed · ₹499/month after the trial</p>
            <ul className="hero-points">
              <li className="hero-point"><i className="ti ti-checklist" aria-hidden="true"></i><span>Score each item</span></li>
              <li className="hero-point"><i className="ti ti-tools" aria-hidden="true"></i><span>Fix gaps with CAPA</span></li>
              <li className="hero-point"><i className="ti ti-file-text" aria-hidden="true"></i><span>Keep evidence in one place</span></li>
            </ul>
          </div>

          <div className="hero-side">
            <div id="hero-auth-card">
              <AuthForm key={authCardMode} variant="embedded" initialMode={authCardMode} onLogin={onLogin} />
            </div>
          </div>
        </div>
      </section>

      {/* TRUST BAR */}
      <div className="trust-bar" role="region" aria-label="Trust indicators">
        <div className="wrap">
          <div className="trust-item"><i className="ti ti-rosette-discount-check" aria-hidden="true"></i> Built by a healthcare operations leader</div>
          <div className="trust-sep" aria-hidden="true"></div>
          <div className="trust-item"><i className="ti ti-shield-check" aria-hidden="true"></i> 50+ accreditations by our expert partner network</div>
          <div className="trust-sep" aria-hidden="true"></div>
          <div className="trust-item"><i className="ti ti-currency-rupee" aria-hidden="true"></i> From ₹499/month</div>
        </div>
      </div>

      {/* PRODUCT PREVIEW */}
      <section className="dashsec" id="preview">
        <div className="wrap check-grid">
          <div>
            <span className="eyebrow"><i className="ti ti-layout-dashboard" aria-hidden="true"></i> Your dashboard</span>
            <h2>See which pillar is <em className="si">holding you back.</em></h2>
            <p>Assessors look at four things, not one. Your dashboard shows each pillar on its own, so you know what to fix first.</p>
            <div className="pillpts">
              <div className="pillpt">
                <i className="ti ti-checklist" aria-hidden="true"></i>
                <b>OE scoring</b>
                <small>Rate each objective element from 1 to 5 and see your weak chapters.</small>
              </div>
              <div className="pillpt">
                <i className="ti ti-chart-line" aria-hidden="true"></i>
                <b>KPI tracking</b>
                <small>Record your indicators month by month. Readiness needs at least three months.</small>
              </div>
              <div className="pillpt">
                <i className="ti ti-users-group" aria-hidden="true"></i>
                <b>Committees</b>
                <small>Set up your committees, plan meetings and keep them active.</small>
              </div>
              <div className="pillpt">
                <i className="ti ti-clipboard-check" aria-hidden="true"></i>
                <b>Clinical audits</b>
                <small>Plan your audits, record findings and track what is completed.</small>
              </div>
            </div>
            <a className="vidcard" href={YOUTUBE_PROMO_URL} target="_blank" rel="noopener noreferrer">
              <span className="vidcard-play" aria-hidden="true"><i className="ti ti-player-play-filled"></i></span>
              <span className="vidcard-txt"><b>Watch the product video</b><small>Opens on YouTube</small></span>
            </a>
          </div>
            <div className="dash">
              <div className="dash-top">
                <span className="dash-title"><i className="ti ti-layout-grid" aria-hidden="true"></i> Readiness overview</span>
                <span className="dash-tag">Sample data</span>
              </div>
              <div className="dash-body">
                <div className="dash-hero">
                  <div className="dash-ring" role="img" aria-label="Sample overall compliance 72 percent">
                    <svg viewBox="0 0 150 150" width="150" height="150" aria-hidden="true">
                      <circle cx="75" cy="75" r="64" fill="none" stroke="#E3EEE8" strokeWidth="13" />
                      <circle cx="75" cy="75" r="64" fill="none" stroke="#0F9D74" strokeWidth="13" strokeLinecap="round" strokeDasharray="289.5 402.1" transform="rotate(-90 75 75)" />
                    </svg>
                    <div className="dash-ring-n"><b>72%</b><small>Overall</small></div>
                  </div>
                  <div className="dash-rules">
                    <div className="dash-verdict"><span>Readiness</span><b>RISKY</b></div>
                    <div className="dash-rule ok"><i aria-hidden="true">✓</i> CORE elements</div>
                    <div className="dash-rule no"><i aria-hidden="true">✗</i> Overall at least 80%</div>
                    <div className="dash-rule no"><i aria-hidden="true">✗</i> Chapters</div>
                    <div className="dash-rule no"><i aria-hidden="true">✗</i> Standards</div>
                  </div>
                </div>
                <div className="dash-pillars">
                  <span className="mid">Scoring · In progress</span>
                  <span className="mid">KPIs · In progress</span>
                  <span className="mid">Committees · In progress</span>
                  <span className="no">Clinical audits · Not started</span>
                </div>
                <div className="dash-chhead"><b>Chapter heatmap</b><button type="button" onClick={onQuickCheck}>Check my readiness</button></div>
                <div className="dash-bar"><span>Care of Patients</span><div><i style={{ width: "84%" }}></i></div><em>84%<small className="ok" aria-label="Pass">✓</small></em></div>
                <div className="dash-bar"><span>Management of Medications</span><div><i style={{ width: "66%" }} className="red"></i></div><em>66%<small className="no" aria-label="Below 80 percent">✗</small></em></div>
                <div className="dash-bar"><span>Infection Prevention &amp; Control</span><div><i style={{ width: "61%" }} className="red"></i></div><em>61%<small className="no" aria-label="Below 80 percent">✗</small></em></div>
                <div className="dash-bar"><span>Facility Management &amp; Safety</span><div><i style={{ width: "74%" }} className="amb"></i></div><em>74%<small className="no" aria-label="Below 80 percent">✗</small></em></div>
                <button type="button" className="dash-cta" onClick={onQuickCheck}><i className="ti ti-clipboard-check" aria-hidden="true"></i> Check my hospital's readiness</button>
              </div>
            </div>
        </div>
      </section>

      {/* FEATURES */}
      <section className="features" id="features">
        <div className="wrap">
          <div className="sec-head">
            <span className="eyebrow"><i className="ti ti-layout-grid" aria-hidden="true"></i> What you get</span>
            <h2>Scoring, documents and follow-up, <em className="si">in one place.</em></h2>
            <p>Everything from the first self-assessment to the day the assessor walks in.</p>
          </div>
          <div className="fgrid">
            <div className="fcard">
              <div className="ic" aria-hidden="true"><i className="ti ti-checklist"></i></div>
              <h3>Score your standards</h3>
              <p>Self-assess every objective element 1–5, with built-in achievement tips on how to meet each one.</p>
            </div>
            <div className="fcard">
              <div className="ic" aria-hidden="true"><i className="ti ti-target-arrow"></i></div>
              <h3>Instant gap analysis</h3>
              <p>See your top gaps ranked by severity and a clear readiness verdict, updated live as you score.</p>
            </div>
            <div className="fcard">
              <div className="ic" aria-hidden="true"><i className="ti ti-tools"></i></div>
              <h3>Fix gaps with CAPA</h3>
              <p>Log corrective and preventive actions against each gap, assign owners, and attach evidence links.</p>
            </div>
            <div className="fcard">
              <div className="ic" aria-hidden="true"><i className="ti ti-users-group"></i></div>
              <h3>Committees, KPIs &amp; audits</h3>
              <p>Ready-made committees, KPI calculators, checklists, mock-drill plans and a Clinical Audit module with worked examples.</p>
            </div>
            <div className="fcard">
              <div className="ic" aria-hidden="true"><i className="ti ti-file-text"></i></div>
              <h3>Policy, SOP &amp; record documents</h3>
              <p>Download ready-to-use documents personalised with your hospital's name. Need a Policy, SOP, Manual, or Record document customised further for your hospital? <a href="mailto:care@accredready.in?subject=Customised%20Policy%2FSOP%2FRecord%20documents" onClick={e => openContact(e, "Customised Policy/SOP/Record documents")} style={{color:"#2563EB", textDecoration:"underline"}}>Contact us</a>.</p>
            </div>
            <div className="fcard">
              <div className="ic" aria-hidden="true"><i className="ti ti-calendar-check"></i></div>
              <h3>PDF reports &amp; scheduling</h3>
              <p>Generate a PDF gap and CAPA report, and plan a full year of committee meetings and mock drills.</p>
            </div>
          </div>
        </div>
      </section>

      {/* HOW IT WORKS */}
      <section className="how" id="how-it-works">
        <div className="wrap">
          <div className="sec-head">
            <span className="eyebrow">How it works</span>
            <h2>See how a hospital closes a gap.</h2>
          </div>
          <div className="how-grid">
            <div className="how-steps">
              <div className="how-step on">
                <i className="ti ti-clipboard-check" aria-hidden="true"></i>
                <div><h3>Assess each standard</h3><p>Rate each objective element from 1 to 5, with guidance on how to meet it.</p></div>
              </div>
              <div className="how-step">
                <i className="ti ti-target-arrow" aria-hidden="true"></i>
                <div><h3>Prioritise the gaps</h3><p>Review gaps by severity and share a chapter-wise PDF report with hospital leadership.</p></div>
              </div>
              <div className="how-step">
                <i className="ti ti-circle-check" aria-hidden="true"></i>
                <div><h3>Track corrective actions</h3><p>Assign an owner, link supporting evidence and check that the change holds up in practice.</p></div>
              </div>
            </div>
            <div className="sample">
              <div className="sample-top"><b><i className="ti ti-building-hospital" aria-hidden="true"></i> Sample hospital</b><span className="dash-tag">Sample audit</span></div>
              <div className="sample-body">
                <h4>Hand hygiene audit</h4>
                <p>The infection control nurse observed 20 hand hygiene opportunities in the ward. Staff followed the procedure in 16 cases.</p>
                <dl>
                  <div><dt>Observed compliance</dt><dd>80%</dd></div>
                  <div><dt>Evidence</dt><dd>Observation sheet</dd></div>
                  <div><dt>Status</dt><dd>Corrective action open</dd></div>
                </dl>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* FREE CHECK */}
      <section className="check" id="free-check">
        <div className="wrap check-grid">
          <div>
            <span className="eyebrow"><i className="ti ti-clipboard-check" aria-hidden="true"></i> Free readiness check</span>
            <h2>Ten questions. <em className="si">Your top three gaps.</em></h2>
            <p>Answer in three minutes. You do not need to sign up to see your result, and your answers stay in your browser.</p>
            <div className="check-cap">The ten areas we ask about</div>
            <ul className="check-topics">
              <li><i className="ti ti-circle-check" aria-hidden="true"></i> Patient hand-over</li>
              <li><i className="ti ti-circle-check" aria-hidden="true"></i> Patient identification</li>
              <li><i className="ti ti-circle-check" aria-hidden="true"></i> High-risk medicines</li>
              <li><i className="ti ti-circle-check" aria-hidden="true"></i> Informed consent</li>
              <li><i className="ti ti-circle-check" aria-hidden="true"></i> Hand hygiene checks</li>
              <li><i className="ti ti-circle-check" aria-hidden="true"></i> Incident reporting</li>
              <li><i className="ti ti-circle-check" aria-hidden="true"></i> CPR training</li>
              <li><i className="ti ti-circle-check" aria-hidden="true"></i> Fire and evacuation</li>
              <li><i className="ti ti-circle-check" aria-hidden="true"></i> Licence list</li>
              <li><i className="ti ti-circle-check" aria-hidden="true"></i> Medical record review</li>
            </ul>
            <button className="btn btn-accent btn-lg" onClick={onQuickCheck}>
              <i className="ti ti-clipboard-check" aria-hidden="true"></i> Start the 3-minute check
            </button>
          </div>
          <div className="check-card">
            <div className="check-card-top"><b>Your result</b><span className="dash-tag">Example</span></div>
            <div className="check-score">10<small> out of 20</small></div>
            <div className="dash-cap">Top 3 gaps to fix first</div>
            <div className="check-gap"><b>Patient identification</b><small>Choose two identifiers and put them on every wristband and form.</small></div>
            <div className="check-gap"><b>Incident reporting</b><small>Start a one-page incident form and a register.</small></div>
            <div className="check-gap"><b>Medical record review</b><small>Pick a small sample of files each month and note what is missing.</small></div>
          </div>
        </div>
      </section>
      {/* TEAM / FOUNDER */}
      <section className="team" id="about">
        <div className="wrap">
          <div className="sec-head">
            <span className="eyebrow">Founder &amp; experts</span>
            <h2>Who's behind AccredReady?</h2>
          </div>
          <div className="who">
            <div className="who-col first">
              <span>Founder</span>
              <h3>Dr. Mehul Upadhyay</h3>
              <p>A certified NABH Quality Manager with over 15 years in healthcare operations. He built AccredReady around the documentation, audit and follow-up work hospital teams handle every day.</p>
              <a href={FOUNDER_LINKEDIN_URL} target="_blank" rel="noopener noreferrer">Founder profile on LinkedIn</a>
            </div>
            <div className="who-col">
              <span>Consulting partner</span>
              <h3>PMS EduCon</h3>
              <p>Based in Ahmedabad, the team supports hospitals and specialty centres with gap analysis, documentation, mock assessments and staff training.</p>
            </div>
            <div className="who-col">
              <span>Accreditation partner</span>
              <h3>Dr. D. Rakesh Khanna</h3>
              <p>An AACI Certified Internal Surveyor with experience in India and the UAE. His work covers hospital operations, quality systems and accreditation preparation.</p>
            </div>
          </div>
        </div>
      </section>

      {/* PROGRAMMES */}
      <section className="progs">
        <div className="wrap">
          <div className="sec-head on-dark">
            <span className="eyebrow on-dark"><i className="ti ti-certificate" aria-hidden="true"></i> Programmes covered</span>
            <h2>All types of NABH accreditation &amp; certification.</h2>
            <p>AccredReady covers multiple NABH programmes — not just one. More are added continuously as the platform expands.</p>
          </div>
          <div className="pgrid">
            <div className="pcard">
              <div className="prog-type"><i className="ti ti-building-hospital" aria-hidden="true"></i> Hospital</div>
              <h4>HCO Full Accreditation</h4>
              <p>Full hospital accreditation standard, end-to-end objective element coverage.</p>
              <div className="validity"><i className="ti ti-clock" aria-hidden="true"></i> Valid for 4 years</div>
            </div>
            <div className="pcard">
              <div className="prog-type"><i className="ti ti-building-community" aria-hidden="true"></i> Small HCO</div>
              <h4>SHCO Full Accreditation</h4>
              <p>Small Healthcare Organisation accreditation, complete chapter coverage.</p>
              <div className="validity"><i className="ti ti-clock" aria-hidden="true"></i> Valid for 4 years</div>
            </div>
            <div className="pcard">
              <div className="prog-type"><i className="ti ti-building-hospital" aria-hidden="true"></i> Hospital</div>
              <h4>HCO Entry-Level Certification</h4>
              <p>Hospital entry-level certification standards — the first step towards full accreditation.</p>
              <div className="validity"><i className="ti ti-clock" aria-hidden="true"></i> Valid for 2 years</div>
            </div>
            <div className="pcard">
              <div className="prog-type"><i className="ti ti-building-community" aria-hidden="true"></i> Small HCO</div>
              <h4>SHCO Entry-Level Certification</h4>
              <p>Small Healthcare Organisation entry-level certification standards.</p>
              <div className="validity"><i className="ti ti-clock" aria-hidden="true"></i> Valid for 2 years</div>
            </div>
            <div className="pcard">
              <div className="prog-type"><i className="ti ti-eye" aria-hidden="true"></i> Eye Care</div>
              <h4>Eye Care Organisation (ECO)</h4>
              <p>Full / Entry-Level accreditation for ophthalmic and eye care hospitals.</p>
            </div>
          </div>
          <p className="prog-note">Additional NABH programmes are in active development as part of AccredReady's ongoing platform expansion.</p>
        </div>
      </section>

      {/* PRICING */}
      <section className="pricing" id="pricing">
        <div className="wrap price-grid">
          <div className="price-left">
            <span className="eyebrow">Pricing</span>
            <h2>One plan per hospital.</h2>
            <p>Try AccredReady for 14 days without payment. Continue monthly and cancel anytime.</p>
            <ul>
                <li>All covered NABH programmes</li>
                <li>Scoring, gap analysis, readiness verdict and CAPA reports</li>
                <li>Policy, SOP and record document downloads</li>
                <li>Clinical audits, KPI tracking and committee calendars</li>
                <li>Checklists and mock-drill plans</li>
            </ul>
          </div>
          <div className="price-right">
            <div className="price-amt">₹499<small> / month</small></div>
            <button className="btn btn-mint btn-lg" onClick={()=>goToAuth("signup")}>Start 14-day free trial</button>
            <a href="mailto:care@accredready.in" onClick={openContact}>Contact the team</a>
          </div>
        </div>
      </section>

      {/* FINAL CTA */}
      <section className="final">
        <div className="wrap">
          <span className="eyebrow on-dark" style={{justifyContent: "center"}}>
            <i className="ti ti-rosette-discount-check" aria-hidden="true"></i> AccredReady
          </span>
          <h2>Accreditation readiness, <em className="si">built and backed</em> end to end.</h2>
          <p>Software from a practising NABH Quality Manager. Consulting from an independent expert network. Financing from a dedicated healthcare partner.</p>
          <button className="btn btn-accent btn-lg" onClick={()=>goToAuth("signup")}>
            <i className="ti ti-rocket" aria-hidden="true"></i> Start free trial
          </button>
          <div className="hero-app" style={{justifyContent: "center", marginTop: 28}}>
            <span className="hero-app-label">Also available on Android</span>
            <a href="https://play.google.com/store/apps/details?id=com.mktech.nabhcompliance" target="_blank" rel="noopener noreferrer">
              <img src="https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png" alt="Get it on Google Play" />
            </a>
          </div>
          <div className="contact-row">
            <div className="item"><div className="k">Website</div><div className="v">accredready.in</div></div>
            <div className="item"><div className="k">Email</div><div className="v">care@accredready.in</div></div>
            <div className="item"><div className="k">Location</div><div className="v">Gujarat — India</div></div>
          </div>
        </div>
      </section>

      {contactSubject !== null && (
        <div className="contact-overlay" onClick={() => setContactSubject(null)}>
          <div className="contact-box" role="dialog" aria-modal="true" aria-label="Contact us" onClick={e => e.stopPropagation()}>
            <button type="button" className="contact-close" aria-label="Close" onClick={() => setContactSubject(null)}>×</button>
            <h3>Contact us</h3>
            <p className="contact-email">{CONTACT_EMAIL}</p>
            <button type="button" className="contact-btn" onClick={copyEmail}>{emailCopied ? "Copied ✓" : "Copy email address"}</button>
            <a className="contact-btn outline" target="_blank" rel="noopener noreferrer"
              href={`https://mail.google.com/mail/?view=cm&fs=1&to=${CONTACT_EMAIL}&su=${encodeURIComponent(contactSubject)}`}>Open in Gmail</a>
          </div>
        </div>
      )}

      <footer>
        <div className="wrap">
          <span>© 2026 AccredReady — NABH Compliance Platform · MK Tech</span>
          <div className="footer-links">
            <a href={COMPANY_LINKEDIN_URL} target="_blank" rel="noopener noreferrer">LinkedIn</a>
            <a href="mailto:care@accredready.in" onClick={openContact}>Contact</a>
            <a href="/terms.html">Terms</a>
            <a href="/privacy.html">Privacy</a>
          </div>
        </div>
      </footer>
    </div>
  );
}
