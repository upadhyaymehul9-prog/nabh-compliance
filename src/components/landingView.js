// Trusted, fixed template. No remote data or form entries are interpolated.
const template = `
<a class="skip" href="#main">Skip to content</a>
<header id="top"><div class="wrap bar">
<a class="logo" href="#top"><img src="/accred-home/mark.svg" alt="">Accred<span>Ready</span></a>
<nav id="nav" aria-label="Main"><a href="#features">Features</a><a href="#programmes">Programmes</a><a href="#documents">Documents</a><a href="#pricing">Pricing</a>
<details id="resources"><summary>Resources <i data-i="down"></i></summary><div class="drop">
<a href="/learn/">NABH learning hub</a>
<a href="/nabh-elc-readiness-checklist/">Entry-level checklist</a>
<a href="/nabh-policy-sop-documents-download">Policy &amp; SOP library</a>
<a href="/nabh-accreditation-cost">Accreditation fees</a>
<a href="#about">Founder &amp; experts</a><a href="#faq">Common questions</a>
</div></details><a class="small-login" href="#login">Sign in</a></nav>
<div class="right"><a class="login" href="#login">Sign in</a><a class="btn trial" href="#signup">Start free trial</a>
<button class="burger" aria-label="Toggle navigation" aria-controls="nav" aria-expanded="false"><i data-i="menu"></i></button></div>
</div></header>
<main id="main">
<section class="hero">
<svg id="waves" viewBox="0 0 1600 720" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="aqua"><stop stop-color="#94e3cb" stop-opacity="0"/><stop offset=".48" stop-color="#80ddc0" stop-opacity=".41"/><stop offset="1" stop-color="#009979" stop-opacity=".65"/></linearGradient></defs></svg>
<div class="wrap opening">
<div class="intro">
<div class="kicker"><i data-i="hospital"></i> For Indian hospital quality teams</div>
<h1>NABH readiness,<br><em>made simple.</em></h1>
<p>Find compliance gaps, assign corrective actions and organise evidence for your hospital’s next NABH assessment.</p>
<div class="actions"><a class="btn" href="/quick-check"><i data-i="clipboard"></i>Check my readiness</a>
<a class="btn secondary" id="promo-video" href="https://www.youtube.com/watch?v=dce5A6swkhY" target="_blank" rel="noopener"><i data-i="play"></i>Watch demo</a></div>
<div class="meta"><i data-i="clock"></i>3-minute check <span>·</span> No sign-up required</div>
</div>
<section class="dashboard" aria-label="Interactive sample dashboard">
<div class="dashhead"><div><i data-i="layout"></i>Readiness overview</div><span class="sample">Demo data</span></div>
<div class="dashbody">
<div class="stats" aria-live="polite">
<div class="ring"><svg viewBox="0 0 164 164" aria-hidden="true"><defs><linearGradient id="progress" x1="1" x2="0" y1="0" y2="1"><stop stop-color="#45d4a1"/><stop offset=".7" stop-color="#009571"/><stop offset="1" stop-color="#006b52"/></linearGradient></defs>
<circle cx="82" cy="82" r="73" stroke="#e0f1eb"/><circle id="arc" cx="82" cy="82" r="73" stroke="url(#progress)" pathLength="100" stroke-dasharray="82 100" stroke-linecap="round" transform="rotate(-90 82 82)"/></svg>
<div><strong id="score">82%</strong><small>Readiness</small></div></div>
<div class="counts">
<div><i data-i="check"></i>Met <b id="met">82</b></div>
<div><i data-i="partial"></i>Partially met <b id="partial">12</b></div>
<div><i data-i="alert"></i>Not met <b id="miss">6</b></div>
</div></div>
<div class="between"><h2>Chapter progress</h2><button id="review">View gaps</button></div>
<div id="bars"></div><button class="try" data-demo><i data-i="hospital"></i>Explore demo hospital</button>
</div></section>
</div></section>
<section class="programmes" id="programmes"><div class="wrap">
<div class="label">Supported programmes</div>
<div class="programlist">
<a href="/nabh-accreditation-software"><i data-i="hospital"></i>HCO Full</a>
<a href="/shco-accreditation-software"><i data-i="clinic"></i>SHCO Full</a>
<a href="/nabh-elc-software"><i data-i="badge"></i>HCO Entry Level</a>
<a href="/nabh-elc-software"><i data-i="file"></i>SHCO Entry Level</a>
<a href="/eco-accreditation-software"><i data-i="eye"></i>Eye Care</a>
</div></div></section>
<section class="wrap block features" id="features">
<div class="label">How it works</div><h2 id="how-it-works">See how a hospital closes a gap.</h2>
<div class="workflow"><div class="steps">
<button aria-pressed="true"><i data-i="clipboard"></i><span><b>Assess each standard</b>Score objective elements with guidance on what to check and which evidence to collect.</span></button>
<button aria-pressed="false"><i data-i="target"></i><span><b>Prioritise the gaps</b>Review gaps by severity and share a chapter-wise PDF report with hospital leadership.</span></button>
<button aria-pressed="false"><i data-i="check"></i><span><b>Track corrective actions</b>Assign an owner, link supporting evidence and verify that the change holds up in practice.</span></button></div>
<div class="example"><div class="mini"><i data-i="hospital"></i> Sample hospital <span>Clinical audit</span></div>
<div id="example" aria-live="polite"></div></div></div>
</section>
<section id="documents"><div class="wrap block library">
<div class="docintro"><div class="label">Document library</div>
<h2>Try the templates.</h2>
<p>See how a policy, an SOP and a register work together to keep hospital documents up to date. Adapt each template to your hospital’s workflow and get it approved before use.</p>
<div class="doctypes" role="group" aria-label="Document type">
<button aria-pressed="true">Policy</button><button aria-pressed="false">SOP</button><button aria-pressed="false">Record</button>
</div>
<a class="btn" id="download" download href="/accred-home/samples/policy.docx"><i data-i="download"></i><span>Download sample policy</span></a>
<a class="librarylink" href="/nabh-policy-sop-documents-download">About the full library</a></div>
<div class="paper" aria-live="polite"><div class="paperbar"><i data-i="hospital"></i> Sample Hospital <small>Illustrative draft</small></div><div id="docbody"></div></div>
</div></section>
<section id="about" class="wrap block people">
<div class="label" id="story">Founder &amp; experts</div>
<h2>Who’s behind AccredReady?</h2>
<div class="bios">
<article><div class="role">Founder</div><h3>Dr. Mehul Upadhyay</h3><p>A certified NABH Quality Manager with over 15 years in healthcare operations. He built AccredReady around the documentation, audit and follow-up work hospital teams handle every day.</p><a href="https://www.linkedin.com/in/dr-mehul-upadhyay-039a07197">Founder profile on LinkedIn</a></article>
<article><div class="role">Consulting partner</div><h3>PMS EduCon</h3><p>Based in Ahmedabad, the team supports hospitals and specialty centres with gap analysis, documentation, mock assessments and staff training.</p></article>
<article><div class="role">Accreditation partner</div><h3>Dr. D. Rakesh Khanna</h3><p>An AACI Certified Internal Surveyor with experience in India and the UAE. His work covers hospital operations, quality systems and accreditation preparation.</p></article>
</div>
</section>
<section id="pricing"><div class="wrap block price">
<div><div class="label">Pricing</div><h2>One plan per hospital.</h2>
<p>Try AccredReady for 14 days without payment. Continue monthly and cancel anytime.</p>
<ul><li>Standards scoring, gap analysis and CAPA reports</li><li>Editable policies, SOPs and record templates</li><li>Clinical audits, KPI tracking and committee calendars</li></ul>
</div><div class="offer"><div><strong>₹499</strong> / month</div><a href="#signup" class="btn">Start 14-day free trial</a><a href="mailto:doctor@accredready.in">Contact the team</a></div>
</div></section>
<section class="wrap block answers" id="faq">
<div><div class="label">Common questions</div><h2>Before you start</h2>
<p>Need help choosing a programme? <a href="mailto:doctor@accredready.in">Email the team</a> about your hospital’s requirements.</p></div>
<div>
<details><summary>How does the free readiness check work?</summary><p>Choose your hospital size and answer 10 questions. You’ll see a score and up to three gaps with suggested next steps. No account is required. The score is a self-check and does not predict accreditation.</p></details>
<details><summary>Can I use the documents in my hospital?</summary><p>Download the available Word templates for your programme, adapt them to your hospital’s procedures and get local approval before use. <a href="/nabh-policy-sop-documents-download">Explore document types</a>.</p></details>
<details><summary>Do I need to enter patient details?</summary><p>No. Keep patient names and identifiers out of your assessments and evidence. Hospital compliance data is stored in Singapore using Supabase. <a href="/privacy.html">Read the privacy policy</a>.</p></details>
<details><summary>What happens after the trial?</summary><p>Continue for ₹499 per hospital each month by UPI or bank transfer. You can cancel by emailing <a href="mailto:doctor@accredready.in">doctor@accredready.in</a>. Partial months are non-refundable.</p></details>
<details><summary>Is AccredReady affiliated with NABH?</summary><p>AccredReady is an independent preparation tool. NABH and QCI do not endorse it. Always verify requirements against the official standards for your programme.</p></details>
</div></section>
</main>
<footer>
<details class="wrap reading"><summary>More NABH guides and checklists</summary><div>
<a href="/nabh-full-form">NABH full form</a><a href="/nabh-guide">Accreditation guide</a>
<a href="/nabh-6th-edition-checklist">6th edition checklist</a><a href="/nabh-6th-edition-standards">6th edition standards</a>
<a href="/nabh-entry-level-certification">Entry-level certification</a><a href="/nabh-internal-audit-checklist">Internal audit checklist</a>
<a href="/nabh-kpi-indicators">Quality indicators</a><a href="/nabh-shco-checklist">SHCO checklist</a>
<a href="/hospital-quality-management">Hospital quality management</a><a href="/blog/">NABH articles</a></div></details>
<div class="wrap"><a class="logo" href="#top"><img src="/accred-home/mark.svg" alt="">Accred<span>Ready</span></a><div class="links"><a href="/learn/">Resources</a><a href="https://play.google.com/store/apps/details?id=com.mktech.nabhcompliance">Android app</a><a href="mailto:doctor@accredready.in">Contact</a><a href="/privacy.html">Privacy</a><a href="/terms.html">Terms</a></div></div><div class="wrap legal">© 2026 AccredReady · MK Tech. Independent preparation software. No affiliation with NABH or QCI.</div></footer>
<dialog aria-labelledby="gaptitle"><form method="dialog"><button aria-label="Close sample gaps"><i data-i="x"></i></button></form><div class="label">Demo data · HCO Full</div><h2 id="gaptitle">Priority gaps</h2><p>Three examples from the sample hospital’s review.</p><div id="gaps"></div><button class="try" data-demo>Try managing these gaps</button><a class="btn" href="/quick-check">Check my hospital’s readiness</a></dialog>
<dialog id="demo" aria-labelledby="demotitle">
<form method="dialog"><button aria-label="Close demo"><i data-i="x"></i></button></form>
<div class="label">Demo hospital · Fictional data</div>
<h2 id="demotitle">Quality workspace</h2>
<p>Try a corrective action on any finding. Changes stay in this page until you reset or reload.</p>
<div class="demometrics" aria-live="polite"></div>
<div class="workspace"><div class="casechoices" role="group" aria-label="Select a sample finding"></div>
<div class="casebody"><h3 id="finding"></h3><p id="evidence"></p>
<label class="field">Corrective action<select id="action"></select></label>
<div class="formpair"><label class="field">Responsible role<select id="owner"></select></label>
<label class="field">Review in<select id="due"><option>7 days</option><option>14 days</option><option>30 days</option></select></label></div>
<div class="verify" hidden><div id="proof"></div><label><input type="checkbox" id="confirmed"> I reviewed the sample follow-up evidence</label></div>
<button class="btn" id="advance">Assign action</button>
<div id="notice" role="status"></div>
</div></div>
<div class="demobottom"><button id="reset">Reset demo</button><a href="#documents" id="viewdocs">Explore sample documents</a><a href="#signup">Start free trial</a></div>
</dialog>`;

export function mountLanding(root, onQuickCheck) {
  const controller = new AbortController();
  const listen = (event, handler) => document.addEventListener(event, handler, { signal: controller.signal });
  const link = document.createElement('link');
  link.rel = 'stylesheet';
  link.href = '/accred-home/home.css';
  document.head.appendChild(link);
  root.innerHTML = template;
  root.querySelectorAll('a[href="/quick-check"]').forEach(a => {
    a.onclick = e => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
      e.preventDefault();
      onQuickCheck();
    };
  });
  
  const $ = q => root.querySelector(q);
  const icons = {
    download:'<path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/>',
    hospital:'<path d="M2 22h20M6 22V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v19M3 22V10h3m12 0h3v12M10 22v-5h4v5M10 7h4m-2-2v4M9 12h1m4 0h1"/>',
    clinic:'<path d="M2 22h20M4 22V9l8-6 8 6v13M12 8v5m-2.5-2.5h5M9 22v-5h6v5M2 10l10-8 10 8"/>',
    badge:'<path d="M8 15 6 22l6-3 6 3-2-7"/><circle cx="12" cy="9" r="7"/><path d="m9 9 2 2 4-4"/>',
    file:'<path d="M4 4a2 2 0 0 1 2-2h8l6 6v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2zM14 2v6h6M8 13l3 3 5-5"/>',
    eye:'<path d="M2 12Q12-5 22 12 12 29 2 12Z"/><circle cx="12" cy="12" r="3"/>',
    clipboard:'<rect x="8" y="2" width="8" height="5" rx="2"/><path d="M8 4H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2h-2M8 14l3 3 5-6"/>',
    clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    play:'<circle cx="12" cy="12" r="10"/><path d="m10 8 6 4-6 4Z" fill="currentColor" stroke-width="1.1"/>',
    down:'<path d="m6 9 6 6 6-6"/>',menu:'<path d="M3 6h18M3 12h18M3 18h18"/>',x:'<path d="M5 5l14 14M19 5 5 19"/>',
    layout:'<rect x="3" y="3" rx="1" width="7" height="7"/><rect x="14" y="3" rx="1" width="7" height="7"/><rect x="3" y="14" rx="1" width="7" height="7"/><rect x="14" y="14" rx="1" width="7" height="7"/>',
    check:'<circle cx="12" cy="12" r="9.5" fill="#e3faf1"/><path d="m8 12 3 3 5-6"/>',
    partial:'<circle cx="12" cy="12" r="9.5" fill="#fffae9"/><path d="M12 6a6 6 0 0 0 0 12Z" fill="currentColor" stroke="none"/>',
    alert:'<circle cx="12" cy="12" r="9.5" fill="#fff1ef"/><path d="M12 7v6m0 3v.5"/>',
    target:'<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>'
  };
  root.querySelectorAll('[data-i]').forEach(el=>{el.setAttribute('aria-hidden','true');el.innerHTML='<svg viewBox="0 0 24 24" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.9" fill="none">'+icons[el.dataset.i]+'</svg>'});
  const waves=$('#waves');
  for(let j=0;j<2;j++){
    for(let i=0;i<=64;i++){
      const t=i/64;
      const d=j===0?'M-30 '+(790-180*t)+' C480 '+(530+280*t)+' 710 '+(1070-620*t)+' 1050 '+(572-144*t)+' S1470 '+(175+380*t)+' 1650 '+(12+320*t):'M-40 '+(720+140*t)+' C550 '+(862-182*t)+' 812 '+(370+320*t)+' 1134 '+(536+155*t)+' S1465 '+(590-190*t)+' 1660 '+(188+248*t);
      const path=document.createElementNS('http://www.w3.org/2000/svg','path');
      path.setAttribute('d',d);path.setAttribute('stroke',j?'#fff':'url(#aqua)');path.setAttribute('opacity',j?'.66':'.55');path.setAttribute('stroke-width','1');path.setAttribute('fill','none');waves.appendChild(path);
    }
  }
  const chapters=[['Access to care',92],['Care of patients',86],['Infection control',68],['Facility safety',82]];
  $('#bars').innerHTML=chapters.map(([name,n])=>'<div class="progressrow"><span>'+name+'</span><div class="track"><span style="width:'+n+'%;'+(n<75?'background:#f2ab35':'')+'"></span></div><b>'+n+'%</b></div>').join('');
  const examples=[
  ['Hand hygiene audit','The infection control nurse observed 20 hand hygiene opportunities in the ward. Staff followed the procedure in 16 cases.',[['Observed compliance','80%'],['Evidence','Observation sheet'],['Status','Partially met']]],
  ['Four missed opportunities','Three of the four missed opportunities occurred on one shift. Review dispenser availability and shift handover practice with the ward lead.',[['Chapter','Infection control'],['Priority','High'],['Review with','Ward lead']]],
  ['Verify the change','The ward lead added a dispenser check at handover. A repeat audit recorded 20 out of 20 compliant observations. Continue monthly monitoring.',[['Owner','Ward lead'],['Evidence','Repeat audit log'],['Action status','Closed']]]];
  const steps=root.querySelectorAll('.steps button');
  function showStep(n){
    const [title,summary,fields]=examples[n];
    $('#example').innerHTML='<h3>'+title+'</h3><p>'+summary+'</p><dl>'+fields.map(([a,b])=>'<div><dt>'+a+'</dt><dd>'+b+'</dd></div>').join('')+'</dl>';
    steps.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===n)));
  }
  steps.forEach((b,n)=>b.addEventListener('click',()=>showStep(n)));
  showStep(0);
  const gaps=[['Hand hygiene observations','The ward recorded four missed opportunities out of 20. Ask the ward lead to review dispenser access and repeat the audit.'],['Fire drill records','The last drill has no attendance record. Ask the safety officer to verify participation and schedule training for absent staff.'],['Patient handover','Two reviewed handovers did not include a documented escalation plan. Ask the nursing lead to review the format and check the next ten handovers.']];
  $('#gaps').innerHTML=gaps.map(([t,s],i)=>'<details name="sample" '+(i===0?'open':'')+'><summary>'+t+'</summary><p>'+s+'</p></details>').join('');
  const dialog=$('dialog');
  $('#review').onclick=()=>dialog.showModal();
  dialog.onclick=e=>{if(e.target===dialog){const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close()}};
  const menu=$('nav'),burger=$('.burger'),resources=$('#resources');
  function toggle(open){menu.classList.toggle('open',open);burger.setAttribute('aria-expanded',String(open));if(!open) resources.open=false}
  burger.onclick=()=>toggle(!menu.classList.contains('open'));
  listen('click',e=>{if(!resources.contains(e.target))resources.open=false;if(e.target.closest('a')||!e.target.closest('header'))toggle(false)});
  listen('keydown',e=>{if(e.key==='Escape'){if(resources.open){resources.open=false;resources.querySelector('summary').focus()}else if(menu.classList.contains('open')){toggle(false);burger.focus()}}});
  
  
  // Each scenario has a fixed follow-up so the example never accepts real hospital information.
  const scenarios = [
    {name:'Hand hygiene',detail:'Four of 20 hand hygiene opportunities were missed. Three occurred during one shift.',roles:['Ward lead','Infection control nurse'],options:[
      ['Check dispensers','A signed handover sheet confirms dispenser checks. The repeat audit found 20 of 20 opportunities met.'],
      ['Coach shift staff','The attendance sheet and a follow-up observation log show all 20 opportunities met on that shift.']]},
    {name:'Fire drill records',detail:'The latest drill report does not show who attended. Participation cannot be verified.',roles:['Safety officer','Training coordinator'],options:[
      ['Train absentees','The safety officer matched the roll call with the roster. The two absentees completed a follow-up drill.'],
      ['Repeat drill with sign-in','The new register lists all rostered staff and the safety officer signed the drill report.']]},
    {name:'Patient handover',detail:'Two handover forms lacked an escalation plan. Review the format and check the next ten forms.',roles:['Nursing lead','Ward lead'],options:[
      ['Add escalation field','The revised form includes an escalation field. All ten reviewed forms contain a plan.'],
      ['Review handovers','The supervisor’s follow-up log confirms ten complete handovers and documented escalation plans.']]}
  ];
  const demo = $('#demo');
  const one = selector=>demo.querySelector(selector);
  const states = ['Open','Assigned','Verified'];
  let selected=0;
  const cleanCases=()=>scenarios.map(()=>({stage:0,role:0,action:0,due:0}));
  let cases=cleanCases();
  const picks=one('.casechoices');
  scenarios.forEach((s,i)=>{
    const b=document.createElement('button');
    b.addEventListener('click',()=>{selected=i;renderCase()});
    picks.appendChild(b);
  });
  function choices(selector,values,index){
    const field=one(selector);
    field.replaceChildren(...values.map(v=>new window.Option(v,v)));
    field.selectedIndex=index;
  }
  function renderCase(){
    const item=cases[selected],s=scenarios[selected];
    one('.demometrics').innerHTML=states.map((v,i)=>'<span><b>'+cases.filter(c=>c.stage===i).length+'</b>'+v+'</span>').join('');
    Array.from(picks.children).forEach((b,i)=>{
      b.innerHTML=scenarios[i].name+'<small>'+states[cases[i].stage]+'</small>';
      b.setAttribute('aria-pressed',String(i===selected));
    });
    one('#finding').textContent=s.name;
    one('#evidence').textContent=s.detail;
    choices('#action',s.options.map(v=>v[0]),item.action);
    choices('#owner',s.roles,item.role);
    one('#due').selectedIndex=item.due;
    demo.querySelectorAll('select').forEach(el=>{el.disabled=item.stage!==0});
    one('.verify').hidden=item.stage===0;
    one('#proof').textContent='Sample evidence · '+s.options[item.action][1];
    one('#confirmed').checked=item.stage===2;
    one('#confirmed').disabled=item.stage===2;
    one('#advance').textContent=['Assign action','Verify and close','Reopen finding'][item.stage];
    one('#advance').disabled=item.stage===1;
    one('#notice').textContent=['','Action assigned. Review the follow-up evidence.','Closed after verification.'][item.stage];
  }
  ['action','owner','due'].forEach(key=>one('#'+key).onchange=e=>{cases[selected][key==='owner'?'role':key]=e.target.selectedIndex;});
  one('#confirmed').onchange=e=>{one('#advance').disabled=!e.target.checked};
  one('#advance').onclick=()=>{
    const c=cases[selected];
    if(c.stage===1&&!one('#confirmed').checked)return;
    c.stage=(c.stage+1)%3;
    renderCase();
    if(c.stage===1)one('#confirmed').focus();
  };
  one('#reset').onclick=()=>{selected=0;cases=cleanCases();renderCase();one('#notice').textContent='Demo reset. All three findings are open.'};
  one('#viewdocs').onclick=()=>demo.close();
  root.querySelectorAll('[data-demo]').forEach(b=>b.onclick=()=>{
    if(dialog.open)dialog.close();
    renderCase();demo.showModal();demo.scrollTop=0;
  });
  const docs = [
    {file:'policy',label:'policy',id:'POL',title:'Document control policy',parts:[['Purpose','Keep the current, approved version of each document available where staff use it.'],['Responsibility','The quality lead maintains the master register. Department leads remove superseded copies.'],['Review','Review after a process change and on the date set by the approving authority.']]},
    {file:'sop',label:'SOP',id:'SOP',title:'Issuing a revised document',parts:[['Prepare','Record the reason for the change, update the version number and submit a draft for review.'],['Approve and issue','Obtain authorisation, update the register and distribute the approved version.'],['Verify','Confirm that departments withdrew old copies and acknowledged the revision.']]},
    {file:'record',label:'record',id:'REG',title:'Master document register',parts:[['Document and owner','Handover procedure · Nursing lead'],['Version and approval','SOP-014 · Version 2.0 · Approved by the quality lead'],['Distribution check','Ward A · Previous copy withdrawn · Receipt acknowledged']]}
  ];
  const docbuttons=root.querySelectorAll('.doctypes button');
  function showDoc(n){
    const d=docs[n];
    $('#docbody').innerHTML='<h3>'+d.title+'</h3><small>QMS-'+d.id+'-001 &nbsp; · &nbsp; Version 1.0 &nbsp; · &nbsp; Preview</small>'+d.parts.map(([k,v])=>'<h4>'+k+'</h4><p>'+v+'</p>').join('');
    $('#download').href='/accred-home/samples/'+d.file+'.docx';
    $('#download span').textContent='Download sample '+d.label;
    docbuttons.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===n)));
  }
  docbuttons.forEach((b,i)=>b.onclick=()=>showDoc(i));
  showDoc(0);
  const scrollToHash = () => {
    const hash = window.location.hash.slice(1);
    const target = hash && document.getElementById(hash);
    if (target && root.contains(target)) target.scrollIntoView();
  };
  link.onload = scrollToHash;
  return () => {
    controller.abort();
    link.onload = null;
    link.remove();
    root.replaceChildren();
  };
}
