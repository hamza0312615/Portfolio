import json, re, os
BASE='/home/hatch/workspace/portfolio-site'
v4=open(BASE+'/index.html').read()
_m=re.search(r'<style>(.*?)</style>', v4, re.S)
css=_m.group(1) if _m else None
_m2=re.search(r'<script>(.*?)</script>', v4, re.S)
js=_m2.group(1) if (_m2 and len(_m2.group(1))>1000) else None
import os as _os
cards=json.loads(open(BASE+'/.data/cards.json').read() if _os.path.exists(BASE+'/.data/cards.json') else open('/tmp/cards.json').read())
WA='https://wa.me/923052353337?text=Hi%20Hamza%2C%20I%20want%20a%20website%20%2F%20AI%20agent%20for%20my%20business.'
WAAUDIT='https://wa.me/923052353337?text=Hi%20Hamza%2C%20please%20check%20my%20website%3A%20'
FIV='https://www.fiverr.com/hamza61699'
FIV_WEB=FIV+'/build-a-modern-business-school-or-restaurant-website'
FIV_AGENT=FIV+'/set-up-and-configure-an-ai-agent-for-your-business'
FIV_VID=FIV+'/create-ai-video-ads-and-short-form-videos-for-your-brand'
FIV_MVP=FIV+'/build-an-ai-chatbot-and-web-app-mvp-for-your-business'

EXTRA_CSS = '''
/* ===== v5 multi-page components ===== */
header.site{position:fixed;top:0;left:0;right:0;z-index:50;display:flex;justify-content:space-between;align-items:center;padding:16px 4vw;background:rgba(10,10,16,.82);backdrop-filter:blur(12px);border-bottom:1px solid #ffffff10}
header.site nav a{margin-left:20px}
header.site nav a.on{color:#ff6a4d}
.nav-cta{margin-left:22px}
.page-hero{padding:150px 4vw 30px;max-width:1280px;margin:0 auto}
.crumbs{color:var(--mut);font-size:12.5px;letter-spacing:1.5px;font-weight:700;text-transform:uppercase}
.crumbs a{color:var(--mut)} .crumbs a:hover{color:#ff6a4d}
h1.page{font-family:'Archivo Black',sans-serif;font-size:clamp(34px,5vw,58px);line-height:1.08;margin:14px 0 12px;max-width:820px}
h1.page .grad,.sales-h1 .grad{background:linear-gradient(92deg,#ff4038,#ff5f3d,#ff8a4d);-webkit-background-clip:text;background-clip:text;color:transparent}
.avail{display:inline-flex;align-items:center;gap:8px;border:1px solid #2fbf713f;background:#2fbf7112;color:#7ee2ae;font-size:12.5px;font-weight:700;padding:7px 13px;border-radius:999px}
.avail i{width:8px;height:8px;border-radius:50%;background:#2fbf71;display:inline-block}
.proof-strip{display:flex;flex-wrap:wrap;gap:10px 26px;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:16px 4vw;max-width:1280px;margin:26px auto 0;color:var(--mut);font-size:13.5px;font-weight:600}
.proof-strip b{color:var(--txt)}
.problems{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:28px}
.prob{background:var(--panel);border:1px solid var(--line);padding:24px}
.prob h3{font-size:16.5px;margin-bottom:7px}
.prob p{color:var(--mut);font-size:14px;line-height:1.6}
.teaser-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:28px}
.teaser{background:var(--panel);border:1px solid var(--line);padding:24px}
.teaser .tp{font-family:'Archivo Black',sans-serif;font-size:26px;color:#ff6a4d;margin:8px 0 4px}
.snapshot{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin:26px 0}
.snap{background:var(--panel);border:1px solid var(--line);padding:18px}
.snap .k{color:var(--mut);font-size:11.5px;font-weight:800;letter-spacing:1.5px;text-transform:uppercase}
.snap .v{font-size:15.5px;font-weight:700;margin-top:6px;line-height:1.45}
.case-body{max-width:820px}
.case-body h2{font-size:24px;margin:30px 0 10px}
.case-body p{color:var(--mut);line-height:1.75;font-size:15.5px;margin-bottom:12px}
.case-body ul{margin:0 0 12px 20px;color:var(--mut);line-height:1.75;font-size:15.5px}
.case-shot{border:1px solid var(--line);margin:8px 0 4px}
.case-shot img{width:100%;display:block}
footer.site{border-top:1px solid var(--line);margin-top:40px}
.cta-band{max-width:1280px;margin:0 auto;padding:56px 4vw 8px;text-align:center}
.cta-band h2{font-family:'Archivo Black',sans-serif;font-size:clamp(28px,4vw,44px)}
.cta-band p{color:var(--mut);margin:10px auto 22px;max-width:560px;line-height:1.6}
.foot-grid{max-width:1280px;margin:0 auto;padding:44px 4vw 30px;display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:30px}
.foot-grid h4{font-size:13px;letter-spacing:2px;text-transform:uppercase;margin-bottom:14px;color:var(--txt)}
.foot-grid a{display:block;color:var(--mut);font-size:14px;padding:4px 0;text-decoration:none}
.foot-grid a:hover{color:#ff6a4d}
.foot-grid p{color:var(--mut);font-size:14px;line-height:1.65}
.foot-bottom{border-top:1px solid var(--line);padding:18px 4vw;text-align:center;color:var(--mut);font-size:13px}
.svc-row{display:grid;grid-template-columns:1fr 1fr;gap:34px;align-items:start;padding:38px 0;border-bottom:1px solid var(--line)}
.svc-row h3{font-size:24px;margin-bottom:8px}
.svc-row p{color:var(--mut);line-height:1.7;font-size:15px}
.svc-row ul{list-style:none;margin-top:12px}
.svc-row li{color:var(--mut);font-size:14.5px;padding:5px 0 5px 22px;position:relative}
.svc-row li::before{content:'\\2713';position:absolute;left:0;color:#ff6a4d;font-weight:800}
@media (max-width:980px){.problems,.teaser-grid{grid-template-columns:1fr}.snapshot{grid-template-columns:repeat(2,1fr)}.foot-grid{grid-template-columns:1fr 1fr}.svc-row{grid-template-columns:1fr}}
@media (max-width:760px){.nav-cta{display:none}header.site nav a{margin-left:13px;font-size:11px}}

/* ===== v5.1 refinement polish (research design guidance + reference sites) ===== */
html{scroll-behavior:smooth}
::selection{background:#ff5f3d;color:#fff}
section{padding:clamp(64px,9vw,104px) 4vw}
h1.page,h2.sec,.sales-h1{letter-spacing:-.02em;text-wrap:balance}
.sec-sub{max-width:65ch}
header.site nav a{position:relative;padding:4px 0}
header.site nav a::after{content:'';position:absolute;left:0;bottom:0;height:2px;width:0;background:linear-gradient(92deg,#ff4038,#ff8a4d);transition:width .25s ease}
header.site nav a:hover::after,header.site nav a.on::after{width:100%}
.btn{transition:transform .2s ease,box-shadow .2s ease,background .2s ease}
.btn:hover{transform:translateY(-2px)}
.btn.red:hover,.btn.wa:hover{box-shadow:0 14px 32px rgba(255,80,50,.28)}
.card,.svc,.cnt,.pkg,.teaser,.prob,.snap{transition:transform .25s ease,border-color .25s ease}
.svc:hover,.cnt:hover,.teaser:hover,.prob:hover{transform:translateY(-4px);border-color:#ff6a4d55}
.card .shot img{transition:transform .35s ease}
.card:hover .shot img{transform:scale(1.03)}
.hero{background:radial-gradient(720px 420px at 85% 8%,rgba(255,95,61,.13),transparent 60%),radial-gradient(600px 380px at 8% 90%,rgba(255,64,56,.07),transparent 60%)}
.portrait-wrap img{box-shadow:0 30px 80px rgba(0,0,0,.5)}
.cta-band{border-top:2px solid transparent;border-image:linear-gradient(92deg,#ff4038,#ff5f3d,#ff8a4d) 1}
.chip{transition:border-color .2s ease,transform .2s ease}
.chip:hover{border-color:#ff6a4d66;transform:translateY(-1px)}
a:focus-visible,button:focus-visible,input:focus-visible,textarea:focus-visible{outline:2px solid #ff6a4d;outline-offset:2px}
details{transition:border-color .2s ease}
details:hover{border-color:#ff6a4d44}
@media (prefers-reduced-motion: reduce){html{scroll-behavior:auto}.btn:hover,.svc:hover,.cnt:hover,.teaser:hover,.prob:hover,.card:hover .shot img{transform:none}}

/* ===== v5.2 audit fixes + uniqueness ===== */
@media (max-width:400px){header.site nav a{margin-left:9px;font-size:10px}header.site{padding:14px 3vw}}
.live-card{display:block;border:1px solid var(--line);background:linear-gradient(135deg,rgba(255,64,56,.10),rgba(255,138,77,.05)),var(--panel);padding:34px 28px;text-decoration:none;margin:8px 0 4px}
.live-card:hover{border-color:#ff6a4d66}
.lc-k{display:block;color:var(--mut);font-size:11.5px;font-weight:800;letter-spacing:2px;text-transform:uppercase}
.lc-t{display:block;font-family:'Archivo Black',sans-serif;font-size:clamp(22px,3.4vw,34px);margin:10px 0 6px;color:var(--txt)}
.lc-u{display:block;color:#ff6a4d;font-weight:700;font-size:15px}
.lc-b{display:inline-block;margin-top:16px;font-weight:800;color:var(--txt);border:1px solid var(--line);padding:10px 18px;background:#ffffff08}
.kicker{background:linear-gradient(92deg,#ff4038,#ff8a4d);-webkit-background-clip:text;background-clip:text;color:transparent}
'''
AGENT_CSS = '''
/* ===== v5.3 AI assistant + agents hub ===== */
#aiFab{position:fixed;left:18px;bottom:18px;z-index:95;display:flex;align-items:center;gap:8px;background:linear-gradient(92deg,#ff4038,#ff8a4d);color:#fff;border:none;border-radius:999px;padding:13px 20px;font:700 14px Inter,system-ui,sans-serif;cursor:pointer;box-shadow:0 14px 32px rgba(255,80,50,.35);transition:transform .2s ease}
#aiFab:hover{transform:translateY(-2px)}
#aiChat{position:fixed;left:18px;bottom:84px;z-index:96;width:min(370px,calc(100vw - 36px));height:min(540px,74vh);display:flex;flex-direction:column;background:#121218;border:1px solid #33333f;border-radius:18px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.6)}
#aiChat[hidden]{display:none}
.ai-head{display:flex;justify-content:space-between;align-items:center;padding:14px 16px;background:linear-gradient(92deg,rgba(255,64,56,.18),rgba(255,138,77,.10));border-bottom:1px solid var(--line)}
.ai-name{font-weight:800;font-size:15px}
.ai-status{font-size:12px;color:#7ee2ae;display:flex;align-items:center;gap:6px;margin-top:2px}
.ai-status i{width:8px;height:8px;border-radius:50%;background:#2fbf71;display:inline-block}
#aiClose{background:none;border:none;color:var(--txt);font-size:22px;cursor:pointer;line-height:1;padding:2px 6px}
.ai-msgs{flex:1;overflow-y:auto;padding:14px;display:flex;flex-direction:column;gap:10px}
.ai-msg{max-width:85%;padding:10px 13px;border-radius:14px;font-size:14px;line-height:1.55;white-space:pre-wrap;word-wrap:break-word}
.ai-msg.bot{background:#1b1b24;border:1px solid var(--line);align-self:flex-start;border-bottom-left-radius:4px}
.ai-msg.user{background:linear-gradient(92deg,#ff4038,#ff8a4d);color:#fff;align-self:flex-end;border-bottom-right-radius:4px}
.ai-msg a{color:#ff8a4d;font-weight:700}
.ai-msg.user a{color:#fff}
.ai-msg.typing{color:var(--mut);font-style:italic}
.ai-chips{display:flex;gap:8px;flex-wrap:wrap;padding:10px 12px;border-top:1px solid var(--line)}
.ai-chips button{background:#ffffff10;border:1px solid var(--line);color:var(--txt);border-radius:999px;padding:7px 12px;font-size:12.5px;font-weight:600;cursor:pointer;font-family:Inter,system-ui,sans-serif}
.ai-chips button:hover{border-color:#ff6a4d}
.ai-input{display:flex;gap:8px;padding:10px 12px;border-top:1px solid var(--line)}
.ai-input input{flex:1;background:#0d0d13;border:1px solid var(--line);border-radius:10px;color:var(--txt);padding:11px 12px;font-size:14px;font-family:Inter,system-ui,sans-serif;min-width:0}
.ai-input button{background:linear-gradient(92deg,#ff4038,#ff8a4d);border:none;color:#fff;border-radius:10px;width:44px;font-size:16px;cursor:pointer;flex:none}
.ai-foot{padding:8px 14px 12px;font-size:12px;color:var(--mut);line-height:1.5}
.ai-foot a{color:#ff8a4d;font-weight:700}
@media (max-width:620px){#aiFab span{display:none}#aiFab{padding:14px 16px}}
/* ===== v5.3.1 WhatsApp triage transcript ===== */
.wa-chat{max-width:560px;margin-top:26px;border:1px solid #33333f;border-radius:18px;overflow:hidden;background:#0b141a;box-shadow:0 24px 60px rgba(0,0,0,.5)}
.wa-head{display:flex;align-items:center;gap:9px;background:#1f2c34;color:#e9edef;padding:13px 16px;font-weight:700;font-size:14.5px}
.wa-dot{width:10px;height:10px;border-radius:50%;background:#25d366;display:inline-block;flex:none}
.wa-sub{margin-left:auto;color:#8696a0;font-weight:600;font-size:12px}
.wa-body{padding:16px 14px;display:flex;flex-direction:column;gap:9px}
.wa-msg{max-width:82%;padding:9px 12px;border-radius:10px;font-size:14px;line-height:1.55;color:#e9edef}
.wa-msg.bot{background:#1f2c34;align-self:flex-start;border-top-left-radius:2px}
.wa-msg.user{background:#005c4b;align-self:flex-end;border-top-right-radius:2px}
.wa-msg .ur{font-size:15.5px;text-align:right}
.wa-msg .tr{color:#aebac1;font-size:12.5px;font-style:italic;margin-top:5px}
/* ===== v5.3.2 enquiry flow options ===== */
.ai-opts{display:flex;flex-wrap:wrap;gap:8px;align-self:flex-start;max-width:92%}
.ai-opts button{background:#ffffff10;border:1px solid #ff6a4d88;color:var(--txt);border-radius:999px;padding:8px 14px;font-size:13px;font-weight:700;cursor:pointer;font-family:Inter,system-ui,sans-serif}
.ai-opts button:hover{background:#ff6a4d33}
/* ===== v5.5 voice agent demo ===== */
.voice-box{max-width:640px;margin-top:26px;background:var(--card);border:1px solid #33333f;border-radius:22px;padding:28px 24px;text-align:center;box-shadow:0 24px 60px rgba(0,0,0,.35)}
.voice-status{color:var(--mut);font-size:15px;min-height:44px;line-height:1.5}
.v-mic{width:92px;height:92px;border-radius:50%;border:none;background:linear-gradient(135deg,#ff3b30,#ff7a45);font-size:40px;cursor:pointer;margin:14px auto;display:block;box-shadow:0 14px 34px rgba(255,80,60,.35);transition:transform .15s}
.v-mic:hover{transform:scale(1.05)}
.v-mic.on{animation:vpulse 1.1s infinite}
@keyframes vpulse{0%{box-shadow:0 0 0 0 rgba(255,90,60,.55)}100%{box-shadow:0 0 0 26px rgba(255,90,60,0)}}
.v-chips{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:8px}
.v-chip{background:#ffffff10;border:1px solid #33333f;color:var(--txt);border-radius:999px;padding:8px 14px;font-size:13px;font-weight:700;cursor:pointer;font-family:Inter,system-ui,sans-serif}
.v-chip:hover{border-color:#ff6a4d88}
.v-form{display:flex;gap:8px;margin-top:16px}
.v-form input{flex:1;background:#14141c;border:1px solid #33333f;border-radius:999px;padding:12px 16px;color:var(--txt);font-size:14.5px;font-family:Inter,system-ui,sans-serif;min-width:0}
.v-log{margin-top:20px;text-align:left;display:flex;flex-direction:column;gap:9px;max-height:340px;overflow-y:auto}
.v-msg{max-width:88%;padding:10px 14px;border-radius:14px;font-size:14.5px;line-height:1.6}
.v-msg.bot{background:#1c1c26;align-self:flex-start}
.v-msg.user{background:linear-gradient(135deg,#ff3b30,#ff7a45);color:#fff;align-self:flex-end}
.v-msg a{color:#ff8a70;font-weight:700}
.v-note{color:var(--mut);font-size:12.5px;margin-top:16px;line-height:1.6}
.flagship{border:1px solid #ff6a4d66;background:linear-gradient(180deg,#ff6a4d14,transparent);border-radius:20px;padding:26px}
'''
if css is not None:
    open(BASE+'/styles.css','w').write(css+EXTRA_CSS+AGENT_CSS)
elif os.path.exists(BASE+'/styles.css'):
    _cur=open(BASE+'/styles.css').read()
    _add=''
    if 'v5.1 refinement polish' not in _cur:
        _add+=EXTRA_CSS[EXTRA_CSS.find('/* ===== v5.1'):EXTRA_CSS.find('/* ===== v5.2')]
    if 'v5.2 audit fixes' not in _cur:
        _add+=EXTRA_CSS[EXTRA_CSS.find('/* ===== v5.2'):]
    if 'v5.3 AI assistant' not in _cur:
        _add+=AGENT_CSS
    if _add:
        open(BASE+'/styles.css','w').write(_cur+_add)
if js is not None:
    open(BASE+'/site.js','w').write(js)
print('assets ready | cards', len(cards))

# ================= shared chrome =================
def head(title, desc, path, schema=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://www.devtechlabs.xyz{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://www.devtechlabs.xyz/assets/portrait.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo+Black&family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
{schema}
</head>
<body>
<canvas id="particles"></canvas>
'''

def header(active=''):
    def on(k): return ' class="on"' if active==k else ''
    return f'''<header class="site">
  <a href="/" class="logo">HAMZA<span>.</span></a>
  <nav>
    <a href="/services"{on('services')}>SERVICES</a><a href="/work"{on('work')}>WORK</a><a href="/pricing"{on('pricing')}>PRICING</a><a href="/about"{on('about')}>ABOUT</a><a href="/contact"{on('contact')}>CONTACT</a>
    <a class="btn wa nav-cta" href="{WA}" target="_blank" rel="noopener" style="padding:10px 18px">Start a Project</a>
  </nav>
</header>
'''

REVEAL_JS = "{REVEAL_TAG}"
REVEAL_TAG = chr(60)+'script'+chr(62)+"document.querySelectorAll('.svc,.cnt,.card,.pkg,.step,.prob,.teaser,.snap').forEach(function(el){el.classList.add('reveal')});"+chr(60)+'/script'+chr(62)
FOOTER = f'''
<footer class="site">
  <div class="cta-band">
    <h2>Let&rsquo;s build something that brings you customers.</h2>
    <p>Tell me about your business in one WhatsApp message. You get a fixed quote in writing &mdash; no pressure, no hidden fees.</p>
    <a class="btn wa" href="{WA}" target="_blank" rel="noopener">Start a project on WhatsApp</a>
    <a class="btn ghost" href="/contact" style="margin-left:10px">Or use the contact form</a>
  </div>
  <div class="foot-grid">
    <div>
      <a href="/" class="logo" style="margin-bottom:12px">HAMZA<span>.</span></a>
      <p>DevTech Labs &mdash; websites &amp; AI agents for businesses, built by Muhammad Hamza, CS student at IST Islamabad and national hackathon finalist.</p>
      <p style="margin-top:10px"><a href="https://github.com/hamza0312615" target="_blank" rel="noopener" style="display:inline;padding:0">GitHub</a> &middot; <a href="https://www.linkedin.com/in/muhammad-hamza-55368a3b4" target="_blank" rel="noopener" style="display:inline;padding:0">LinkedIn</a> &middot; <a href="{FIV}" target="_blank" rel="noopener" style="display:inline;padding:0">Fiverr</a></p>
    </div>
    <div><h4>Pages</h4>
      <a href="/">Home</a><a href="/ai-agents">AI Agents Portfolio</a><a href="/agents">All 16 Agents</a><a href="/voice-agent">Voice Agent ⭐</a><a href="/services">Services</a><a href="/work">Work</a><a href="/pricing">Pricing</a><a href="/about">About</a><a href="/contact">Contact</a><a href="/free-website-check">Free Website Check</a>
    </div>
    <div><h4>Services</h4>
      <a href="/services/ai-agents">AI Agents</a><a href="/services/business-websites">Business Websites</a><a href="/services/web-apps">Web Apps &amp; AI Tools</a><a href="/services/ai-video-ads">AI Video Ads</a><a href="/pricing">Packages &amp; Pricing</a>
    </div>
    <div><h4>Contact</h4>
      <a href="{WA}" target="_blank" rel="noopener">WhatsApp: +92 305 2353337</a>
      <a href="mailto:hamzarajpoot0312615@gmail.com">hamzarajpoot0312615@gmail.com</a>
      <a href="/contact">Contact form</a>
      <p style="margin-top:8px">Islamabad, Pakistan &middot; working worldwide, remotely</p>
    </div>
  </div>
  <div class="foot-bottom">&copy; 2026 Muhammad Hamza &mdash; DevTech Labs. Every project on this site is real and live.</div>
</footer>
<button id="aiFab" type="button" aria-label="Open Hamza's AI assistant" aria-expanded="false">🤖<span>Ask my AI</span></button>
<div id="aiChat" role="dialog" aria-label="Hamza's AI assistant" hidden>
  <div class="ai-head">
    <div><div class="ai-name">Hamza&rsquo;s AI Assistant</div><div class="ai-status"><i></i> Online &mdash; instant answers</div></div>
    <button id="aiClose" type="button" aria-label="Close assistant">&times;</button>
  </div>
  <div class="ai-msgs" id="aiMsgs"></div>
  <div class="ai-chips" id="aiChips">
    <button type="button" data-flow="quote">📋 Get a quote</button>
    <button type="button" data-q="What are your prices?">💰 Prices</button>
    <button type="button" data-q="What can an AI agent do for my business?">🤖 AI agents</button>
    <button type="button" data-q="Tell me about your WhatsApp bot">💬 WhatsApp bot</button>
    <button type="button" data-q="Show me your projects">🚀 Projects</button>
    <button type="button" data-q="How do I start a project?">✅ Start a project</button>
  </div>
  <form class="ai-input" id="aiForm">
    <input id="aiText" type="text" placeholder="Ask about services, prices, projects…" autocomplete="off" maxlength="300">
    <button type="submit" aria-label="Send">➤</button>
  </form>
  <div class="ai-foot">Instant answers about Hamza&rsquo;s work &mdash; for a real project, <a href="{WA}" target="_blank" rel="noopener">message him on WhatsApp</a>.<span id="aiMode"></span></div>
</div>
<a class="wafloat" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">\U0001F4AC</a>
{REVEAL_TAG}<script src="/site.js"></script>
</body>
</html>'''

def page_hero(crumb, h1, sub, active):
    return header(active)+f'''
<div class="page-hero">
  <div class="crumbs">{crumb}</div>
  <h1 class="page">{h1}</h1>
  <p class="sec-sub" style="margin-top:0">{sub}</p>
</div>'''
print('chrome ready')

# ================= HOME =================
PERSON_SCHEMA='''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"ProfessionalService","name":"DevTech Labs — Muhammad Hamza","description":"Websites and AI agents for businesses, built by Muhammad Hamza.","url":"https://www.devtechlabs.xyz/","email":"hamzarajpoot0312615@gmail.com","telephone":"+92-305-2353337","address":{"@type":"PostalAddress","addressLocality":"Islamabad","addressCountry":"PK"},"areaServed":"Worldwide","founder":{"@type":"Person","name":"Muhammad Hamza","jobTitle":"Web Developer & AI Agent Builder","sameAs":["https://github.com/hamza0312615","https://www.linkedin.com/in/muhammad-hamza-55368a3b4"]}}
</script>'''

def case_link(slug):
    return f'<a class="l-live" href="/work/{slug}">Case study</a>'

# featured cards: Mega(0), AQUORA(1), PSL(2), AgriTwin(3) with case links injected before GitHub link where applicable
feat=[]
for i,slug in [(0,'visiondx-mega'),(1,None),(2,'paksign'),(3,'agritwin')]:
    c=cards[i]
    if slug:
        c=c.replace('<a class="l-git"', case_link(slug)+'<a class="l-git"',1)
    feat.append(c)
featured='\n    '.join(feat)

home = head('AI Web Developer & Custom Software Development | DevTech Labs'  # SEO 28Dec2026: live HTML edited directly; generator stale (work/pricing counts) - sync before rerun,
  'I build fast business websites and AI agents that answer customers, take bookings and follow up for you. Real projects, real prices, fixed quote in writing.',
  '/', PERSON_SCHEMA)
home += header('home')
home += f'''
<div class="hero" id="home">
  <div class="hero-grid">
    <div>
      <span class="avail"><i></i> Available for new projects</span>
      <h1 class="sales-h1" style="margin-top:18px">Websites &amp; <span class="grad">AI agents</span> that bring you customers.</h1>
      <div class="roleline">I build <span id="role">business websites</span></div>
      <p class="lead">I design and build fast, modern websites and AI agents that answer your customers, take bookings and follow up for you &mdash; so you don&rsquo;t lose business while you sleep. You talk directly with me, the developer, from first message to launch. No agency middlemen, no hidden fees.</p>
      <div class="cta">
        <a class="btn wa" href="{WA}" target="_blank" rel="noopener">Start a project</a>
        <a class="btn ghost" href="/work">See my work</a>
        <a class="btn ghost" href="/pricing">See packages</a>
      </div>
      <div class="chips">
        <span class="chip">\u2605 Top 12 Finalist &mdash; Google AI Seekho 2026</span>
        <span class="chip">\u2605 Top 10 &mdash; GDG IST Innovators Challenge</span>
        <span class="chip">\u2713 Fixed quote in writing, before we start</span>
      </div>
    </div>
    <div class="portrait-wrap"><img src="/assets/portrait.jpg" alt="Muhammad Hamza" fetchpriority="high"></div>
  </div>
  <div class="stats">
    <div class="stat"><div class="num" data-count="33">33</div><div class="lbl">GitHub repositories</div></div>
    <div class="stat"><div class="num" data-count="10">10</div><div class="lbl">Live websites</div></div>
    <div class="stat"><div class="num" data-count="15">15</div><div class="lbl">Featured projects</div></div>
    <div class="stat"><div class="num" data-count="2">2</div><div class="lbl">National finalist finishes</div></div>
  </div>
</div>
<div class="proof-strip"><span><b>Top 12</b> Google AI Seekho 2026</span><span><b>Top 10</b> GDG IST Innovators</span><span><b>NASA Space Apps</b> Team DevTech</span><span><b>5\u2605</b> Fiverr buyer rating</span><span><b>15</b> real projects live below</span></div>
<div class="marquee"><div id="mq"><span>VISIONDX \u2726 AQUORA \u2726 PSL TRANSLATOR \u2726 AGRITWIN \u2726 RESQNET \u2726 NEON CIRCUIT \u2726 MEDICONNECT AI \u2726 RAPIDAID AI \u2726 WORLD EXPLORER \u2726 BALLOON POP DELUXE \u2726 </span><span>VISIONDX \u2726 AQUORA \u2726 PSL TRANSLATOR \u2726 AGRITWIN \u2726 RESQNET \u2726 NEON CIRCUIT \u2726 MEDICONNECT AI \u2726 RAPIDAID AI \u2726 WORLD EXPLORER \u2726 BALLOON POP DELUXE \u2726 </span></div></div>

<section id="problems">
  <div class="kicker">The problem</div>
  <h2 class="sec">Losing customers quietly?</h2>
  <div class="problems">
    <div class="prob"><h3>Slow replies lose sales</h3><p>A customer messages your business and waits hours for an answer. By then, they have already bought from someone faster.</p></div>
    <div class="prob"><h3>An old website leaks trust</h3><p>Most visitors judge your business in seconds, on a phone. A slow, outdated site sends them straight to a competitor.</p></div>
    <div class="prob"><h3>Enquiries you never see</h3><p>No follow-up, no reminders, no capture system &mdash; enquiries slip away silently, every single week.</p></div>
  </div>
  <p class="sec-sub" style="margin-top:22px">A modern website + an AI agent fixes all three &mdash; it answers instantly, follows up automatically, and never sleeps. <a href="/services" style="color:#ff6a4d;font-weight:700">See how &rarr;</a></p>
</section>

<section id="services" style="padding-top:0">
  <div class="kicker">Services</div>
  <h2 class="sec">What I can build for you</h2>
  <div class="svc-grid">
    <div class="svc"><span class="badge">MOST IN DEMAND</span>
      <h3>AI Agents</h3>
      <p>An agent that works for your business around the clock &mdash; answers customers, captures enquiries, takes bookings and follows up. Not just a chatbot: an agent that does the work.</p>
      <div class="from">From <b>$120</b> &mdash; <a href="/services/ai-agents" style="color:#ff6a4d">details &amp; pricing</a></div>
    </div>
    <div class="svc">
      <h3>Business Websites</h3>
      <p>For schools, restaurants, clinics, shops and services &mdash; a fast, modern website that turns visitors into calls, bookings and customers.</p>
      <div class="from">From <b>$80</b> &mdash; <a href="/services/business-websites" style="color:#ff6a4d">details &amp; pricing</a></div>
    </div>
    <div class="svc">
      <h3>Web Apps &amp; AI Tools</h3>
      <p>Dashboards, MVPs and AI-powered tools. My own VisionDX platform runs 12 AI diagnostic tools &mdash; imagine a tool like that for your business.</p>
      <div class="from">From <b>$95</b> &mdash; <a href="/services/web-apps" style="color:#ff6a4d">details &amp; pricing</a></div>
    </div>
    <div class="svc">
      <h3>AI Video Ads</h3>
      <p>Short, scroll-stopping videos for your brand &mdash; product ads and promos made with AI and editing craft, ready to post.</p>
      <div class="from">From <b>$45</b> &mdash; <a href="/services/ai-video-ads" style="color:#ff6a4d">details &amp; pricing</a></div>
    </div>
  </div>
</section>

<section id="featured" style="padding-top:0">
  <div class="kicker">Featured work</div>
  <h2 class="sec">Real projects, live now</h2>
  <div class="grid" style="margin-top:28px">
    {featured}
  </div>
  <p style="margin-top:26px"><a class="btn red" href="/work">See all 15 projects</a></p>
</section>
'''
# agent terminal block from v4
term=re.search(r'<section id="agent".*?</section>', v4, re.S).group(0)
home += term.replace('style="padding-top:64px"','style="padding-top:0"')
home += f'''
<section id="agents" style="padding-top:0">
  <div class="kicker">AI agents, live</div>
  <h2 class="sec">Meet the agents</h2>
  <p class="sec-sub">Not promises &mdash; agents I have actually built and shipped. There are <b style="color:var(--txt)">16 of them</b>: live demos on this site, real project agents, and agents I build for businesses. One is on this page right now &mdash; ask it anything.</p>
  <div class="count-grid">
    <div class="cnt"><h3>🤖 Portfolio AI Assistant</h3><p>Live on this website. It answers visitor questions about my services, prices and projects instantly &mdash; the same kind of agent I can put on your business website.</p><p style="margin-top:12px"><button class="btn red open-ai" type="button">Try it &mdash; ask a question</button></p></div>
    <div class="cnt"><h3>💬 WhatsApp Triage Bot</h3><p>Built into VisionDX Mega, my AI health platform: patients talk to it in Urdu &mdash; typing or voice notes &mdash; and the bot triages them, checks red-flag symptoms like chest pain and breathing trouble, and offers the nearest clinic. Live on Twilio; a real conversation is in the case study.</p><p style="margin-top:12px"><a href="/work/visiondx-mega" style="color:#ff6a4d;font-weight:700">Read the case study &rarr;</a></p></div>
    <div class="cnt"><h3>🏪 Business AI Agent</h3><p>For clinics, restaurants, schools and shops: answers customers 24/7, takes bookings, captures leads and follows up &mdash; on your website and WhatsApp. From $120.</p><p style="margin-top:12px"><a href="/services/ai-agents" style="color:#ff6a4d;font-weight:700">Details &amp; pricing &rarr;</a> &middot; <a href="{FIV_AGENT}" target="_blank" rel="noopener" style="color:#ff6a4d;font-weight:700">Order on Fiverr</a></p></div>
    <div class="cnt"><h3>🧠 AI Health Agents</h3><p>VisionDX Mega runs 12 AI diagnostic tools &mdash; medical report analysis, symptom checking and a sign-language translator &mdash; a Top 12 finalist at Google AI Seekho 2026.</p><p style="margin-top:12px"><a href="/work/visiondx-mega" style="color:#ff6a4d;font-weight:700">See it &rarr;</a></p></div>
    <div class="cnt"><h3>🧩 AI Chatbot &amp; Web App MVP</h3><p>A custom chatbot or AI tool for your business idea &mdash; dashboards, OCR, smart forms &mdash; with a working prototype in days, from $95.</p><p style="margin-top:12px"><a href="{FIV_MVP}" target="_blank" rel="noopener" style="color:#ff6a4d;font-weight:700">Order on Fiverr &rarr;</a></p></div>
    <div class="cnt"><h3>📲 Your agent, next</h3><p>Every agent above started as one WhatsApp message. Tell me what your business needs and you get a fixed quote in writing &mdash; no pressure, no hidden fees.</p><p style="margin-top:12px"><a class="btn wa" href="{WA}" target="_blank" rel="noopener">Start on WhatsApp</a></p></div>
  </div>
  <div class="flagship" style="margin-top:26px;text-align:left">
    <div class="kicker">⭐ Flagship — the hardest agent in the market</div>
    <h3 style="font-size:clamp(22px,3vw,30px);margin:6px 0 8px">The Voice AI Receptionist — talk to it, live</h3>
    <p style="color:var(--mut);line-height:1.7;font-size:15.5px;max-width:640px">Voice receptionists are the #1 most-wanted AI service of 2026. Mine is working on this site: tap through, allow the mic, and ask it anything out loud — it answers back in voice.</p>
    <p style="margin-top:14px"><a class="btn red" href="/voice-agent">🎤 Talk to the Voice Agent</a></p>
  </div>
  <p style="margin-top:26px"><a class="btn red" href="/agents">See all 16 agents &rarr;</a> <a class="btn ghost" href="/ai-agents" style="margin-left:10px">AI Agents portfolio page</a></p>
</section>
'''
home += f'''
<section id="process" style="padding-top:0">
  <div class="kicker">Simple process</div>
  <h2 class="sec">From first message to launch</h2>
  <div class="steps">
    <div class="step"><div class="n">1</div><h3>Free discovery chat</h3><p>Message me on WhatsApp and tell me about your business and your goal. Five minutes is enough.</p></div>
    <div class="step"><div class="n">2</div><h3>Fixed quote in writing</h3><p>You get the scope, timeline and exact price in writing &mdash; before anything starts. No surprises later.</p></div>
    <div class="step"><div class="n">3</div><h3>Build &amp; review</h3><p>I design and build your project, share a live preview link, and refine it with your feedback.</p></div>
    <div class="step"><div class="n">4</div><h3>Launch &amp; support</h3><p>Your project goes live, full ownership hands over to you, and I stay available through the support window.</p></div>
  </div>
</section>

<section id="proof" style="padding-top:0">
  <div class="kicker">Proof, not promises</div>
  <h2 class="sec">Results on the record</h2>
  <div class="count-grid">
    <div class="cnt"><h3>\U0001F3C6 Top 12 Finalist &mdash; Google AI Seekho 2026</h3><p>VisionDX Mega, my AI health-diagnostics platform, reached the national finals of Google&rsquo;s AI competition. <a href="/work/visiondx-mega" style="color:#ff6a4d;font-weight:700">Read the case study</a></p></div>
    <div class="cnt"><h3>\U0001F3C6 Top 10 &mdash; GDG IST Innovators Challenge</h3><p>Top-ten finish in the Google Developer Groups innovation challenge at IST Islamabad.</p></div>
    <div class="cnt"><h3>\U0001F680 NASA Space Apps 2026</h3><p>Team DevTech, Islamabad &mdash; AgriTwin, a farm-planning tool built on NASA satellite data. <a href="/work/agritwin" style="color:#ff6a4d;font-weight:700">Read the case study</a></p></div>
    <div class="cnt"><h3>\U0001F393 A real client website, live</h3><p>FG Public School Boys, Kharian Cantt &mdash; a complete school website, designed and built by me. <a href="/work/fg-school" style="color:#ff6a4d;font-weight:700">Read the case study</a></p></div>
    <div class="cnt"><h3>\u2B50 5-star rated on Fiverr</h3><p>My first Fiverr website order earned a 5-star buyer rating (July 2025) &mdash; and the shop has grown to four services since.</p></div>
    <div class="cnt"><h3>\U0001F4BB 15 real projects, live</h3><p>Not mockups &mdash; real, working websites and apps you can open right now on the <a href="/work" style="color:#ff6a4d;font-weight:700">work page</a>.</p></div>
  </div>
  <div class="audit">
    <div>
      <h3>Already have a website? Get a free check.</h3>
      <p>Send me your link and I&rsquo;ll check its speed, mobile experience and SEO basics &mdash; a short, honest report within 48 hours. No obligation, no spam.</p>
    </div>
    <a class="btn wa" href="/free-website-check">Get my free check</a>
  </div>
</section>

<section id="pricing-teaser" style="padding-top:0">
  <div class="kicker">Transparent pricing</div>
  <h2 class="sec">Prices in the open</h2>
  <div class="teaser-grid">
    <div class="teaser"><h3>Business Website</h3><div class="tp">from $80</div><p style="color:var(--mut);font-size:14px;line-height:1.6">Launch site to full business website. Delivery in 3&ndash;7 days.</p></div>
    <div class="teaser"><h3>AI Agent</h3><div class="tp">from $120</div><p style="color:var(--mut);font-size:14px;line-height:1.6">Set up, trained on your business, connected to your website.</p></div>
    <div class="teaser"><h3>AI Video Ads</h3><div class="tp">from $45</div><p style="color:var(--mut);font-size:14px;line-height:1.6">Short-form ads ready for Reels, TikTok and Shorts.</p></div>
  </div>
  <p style="margin-top:24px"><a class="btn red" href="/pricing">See all packages</a></p>
</section>

<section id="faq" class="faq" style="padding-top:0">
  <div class="kicker">Questions</div>
  <h2 class="sec">Before you ask</h2>
  <details><summary>How fast can my website be ready?</summary><p>Most business websites take 3&ndash;7 days. Bigger projects get an exact timeline in your written quote before we start.</p></details>
  <details><summary>How do we start?</summary><p>Message me on WhatsApp, or order through Fiverr where your payment stays protected until delivery. Either way, you get the fixed quote in writing first.</p></details>
  <details><summary>Do I own my website?</summary><p>Yes &mdash; 100%. The code, content and design are yours after final payment. No lock-in.</p></details>
  <details><summary>Can you add an AI agent to my existing website?</summary><p>Yes. Agents can be added to most existing websites and connected to your forms and WhatsApp.</p></details>
  <details><summary>Do you work with clients outside Pakistan?</summary><p>Yes &mdash; I work remotely with clients worldwide, with live preview links and everything agreed in writing.</p></details>
</section>
'''
home += FOOTER
open(BASE+'/index.html','w').write(home)
print('home written', len(home))

# ================= SERVICES OVERVIEW =================
svc = head('Custom Software Development Services — AI Agents, Websites & Apps | DevTech Labs',
  'Four services, one goal: more customers. AI agents from $120, business websites from $80, web apps from $95, AI video ads from $45. Fixed quote in writing.',
  '/services')
svc += page_hero('<a href="/">Home</a> / Services', 'Services that bring you <span class="grad">customers</span>',
  'Every service starts with a free chat and a fixed quote in writing. Pick a service to see exactly what is included, who it is for, and what it costs.', 'services')
ROWS = [
 ('AI Agents','/services/ai-agents','$120','MOST IN DEMAND',
  'An AI agent is a worker that never sleeps. It answers your customers instantly, captures every enquiry, takes bookings and follows up &mdash; trained on your business, in your voice. This is the service businesses ask me for most, because it pays for itself in saved time and saved leads.',
  ['Customer enquiries answered instantly, 24/7','Bookings, orders &amp; lead capture','Follow-ups and reminders, automatically','Connected to your website and WhatsApp'],
  FIV_AGENT),
 ('Business Websites','/services/business-websites','$80','',
  'A business website has one job: turn visitors into calls, bookings and customers. I build fast, mobile-first websites for schools, restaurants, clinics, shops and service businesses &mdash; designed to look trustworthy in the first five seconds.',
  ['Modern, mobile-first design that loads fast','WhatsApp &amp; call buttons everywhere','Google-friendly (basic SEO setup)','You own your website 100%'],
  FIV_WEB),
 ('Web Apps &amp; AI Tools','/services/web-apps','$95','',
  'When a website is not enough, you need a tool: a dashboard, a booking system, an AI feature your customers use. I build web apps and MVPs the same way I built VisionDX &mdash; 12 working AI tools, live today.',
  ['Custom dashboards &amp; admin panels','AI features: chat, vision, OCR, reports','Logins, data and smart forms','Working prototype in days, not months'],
  FIV_MVP),
 ('AI Video Ads','/services/ai-video-ads','$45','',
  'Short videos that stop the scroll. Product ads, caf&eacute; promos and brand clips for Reels, TikTok and Shorts &mdash; made with AI production and editing craft, in your brand&rsquo;s colours, ready to post.',
  ['Reels, TikTok &amp; YouTube Shorts ready','Captions and your brand styling','Product, food &amp; service ads','Fast turnaround'],
  FIV_VID),
]
body=''
for name,url,price,badge,desc,items,fiv in ROWS:
    lis=''.join(f'<li>{i}</li>' for i in items)
    body += f'''<div class="svc-row">
  <div><h3>{name}</h3><p>{desc}</p>
  <div class="from" style="margin-top:14px;font-weight:800">From <b style="color:#ff6a4d">{price}</b></div></div>
  <div><ul>{lis}</ul>
  <div class="cta" style="margin-top:14px"><a class="btn red" href="{url}">Details &amp; pricing</a><a class="btn ghost" href="{fiv}" target="_blank" rel="noopener">Order on Fiverr</a></div></div>
</div>'''
svc += f'''<section style="padding-top:10px">
{body}
</section>
<section style="padding-top:0">
  <div class="kicker">How I work</div>
  <h2 class="sec">What you can count on</h2>
  <div class="count-grid">
    <div class="cnt"><h3>Fixed quote in writing</h3><p>Scope, price and timeline agreed before any work starts. The price you approve is the price you pay.</p></div>
    <div class="cnt"><h3>You own everything</h3><p>Your website, code, content and design are 100% yours after final payment. No lock-in, ever.</p></div>
    <div class="cnt"><h3>Direct developer access</h3><p>No account managers passing messages. You talk directly with me &mdash; the person building your project.</p></div>
    <div class="cnt"><h3>Revisions included</h3><p>You review a live preview and give feedback. We refine it together until it looks and works right.</p></div>
    <div class="cnt"><h3>Fast &amp; mobile-first</h3><p>Most customers visit on phones. Every build is responsive, quick to load and easy to use on any screen.</p></div>
    <div class="cnt"><h3>Support after launch</h3><p>Launch is not goodbye. Every project includes a support window for fixes and questions.</p></div>
  </div>
</section>'''
svc += FOOTER
open(BASE+'/services.html','w').write(svc)
print('services written', len(svc))

# ================= SERVICE PAGES x4 =================
def service_page(slug, name, price, tiers, answer, includes, whofor, steps3, related, faq3, fiv, extra=''):
    schema=f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Service","name":"{name} — DevTech Labs","provider":{{"@type":"ProfessionalService","name":"DevTech Labs — Muhammad Hamza"}},"areaServed":"Worldwide","offers":{{"@type":"Offer","priceCurrency":"USD","price":"{price.replace('$','')}"}},"url":"https://www.devtechlabs.xyz/services/{slug}"}}
</script>'''
    rel=''.join(f'<p style="margin:8px 0"><a href="{u}" style="color:#ff6a4d;font-weight:700">{t}</a></p>' for t,u in related)
    inc=''.join(f'<li>{i}</li>' for i in includes)
    st=''.join(f'<div class="step"><div class="n">{n}</div><h3>{t}</h3><p>{d}</p></div>' for n,t,d in steps3)
    fq=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq3)
    pg = head(f'{name} — from {price} | DevTech Labs, Muhammad Hamza',
      answer[:155], f'/services/{slug}', schema)
    pg += page_hero(f'<a href="/">Home</a> / <a href="/services">Services</a> / {name}', name.replace('AI Agents','AI <span class="grad">Agents</span>'),
      answer, 'services')
    pg += f'''<section style="padding-top:6px">
  <div class="svc-row" style="border-bottom:none;padding-top:10px">
    <div><h3>What is included</h3><ul>{inc}</ul>
    <div class="from" style="margin-top:16px;font-weight:800">Packages: <b style="color:#ff6a4d">{tiers}</b></div>
    <div class="cta" style="margin-top:16px"><a class="btn red" href="{fiv}" target="_blank" rel="noopener">Order on Fiverr</a><a class="btn wa" href="{WA}" target="_blank" rel="noopener">Ask on WhatsApp</a></div></div>
    <div><h3>Who this is for</h3><p style="color:var(--mut);line-height:1.7;font-size:15px">{whofor}</p>
    <h3 style="margin-top:22px">Related work</h3>{rel}</div>
  </div>
  <div class="kicker" style="margin-top:20px">How it works</div>
  <h2 class="sec" style="font-size:clamp(28px,4vw,44px)">Three simple steps</h2>
  <div class="steps" style="grid-template-columns:repeat(3,1fr)">{st}</div>
  <div class="faq" style="margin-top:36px"><div class="kicker">Questions</div><h2 class="sec" style="font-size:clamp(28px,4vw,44px)">Before you ask</h2>{fq}</div>
</section>'''
    pg += extra
    pg += FOOTER
    open(f'{BASE}/services/{slug}.html','w').write(pg)
    print('service page', slug, len(pg))

service_page('ai-agents','AI Agents','$120','$120 / $250 / $450',
 'An AI agent for your business, set up and trained by me, starts at $120. It answers customer enquiries instantly, 24/7, takes bookings and captures leads, and follows up automatically &mdash; connected to your website and WhatsApp, usually live within a week.',
 ['Agent set up and configured for your business','Trained on your services, prices &amp; FAQs','Connected to your website (and WhatsApp on higher tiers)','Enquiry capture, bookings &amp; follow-ups','Tested with you before launch','Handover session + support window'],
 'Clinics, salons, restaurants, schools, real-estate and service businesses that get enquiries on WhatsApp and the web &mdash; and lose them when replies are slow. If customers ask the same questions every day, an agent answers them better and faster than a busy human can.',
 [(1,'Tell me your business','One WhatsApp chat: your services, your common questions, how you take bookings.'),
  (2,'I build &amp; train your agent','The agent learns your business, gets connected to your website, and we test it together.'),
  (3,'It starts working 24/7','Enquiries answered instantly, leads captured and followed up &mdash; you just see the results.')],
 [('VisionDX Mega — my own AI platform with a WhatsApp triage bot','/work/visiondx-mega'),('See all my work','/work')],
 [('How is an agent different from a chatbot?','A chatbot only talks. An agent also acts: it captures the lead, books the slot, sends the follow-up. Talking is one of its tools, not the whole job.'),
  ('Do I need a new website for an agent?','No. Agents can be added to most existing websites, and connected to your forms and WhatsApp.'),
  ('What does the agent need from me?','Your service list, prices and common questions &mdash; one short chat is enough for me to train it.')],
 FIV_AGENT,
 extra=f'''<section style="padding-top:0">
  <div class="kicker">See it working</div>
  <h2 class="sec" style="font-size:clamp(28px,4vw,44px)">Agents I have already built</h2>
  <a class="live-card" href="/work/visiondx-mega"><span class="lc-k">Live example</span><span class="lc-t">WhatsApp Triage Bot &mdash; VisionDX Mega</span><span class="lc-u">Patients message or send voice notes in Urdu; the bot triages, checks red-flag symptoms, and offers the nearest clinic.</span><span class="lc-b">Read the case study</span></a>
  <a class="live-card" href="/?ask=quote"><span class="lc-k">Live agent</span><span class="lc-t">Business Enquiry Agent</span><span class="lc-u">Answer 4 quick questions and your enquiry lands with Hamza on WhatsApp &mdash; ready for a fixed quote.</span><span class="lc-b">Start an enquiry</span></a>
  <div class="cnt" style="margin-top:18px"><h3>🤖 Try an agent right here</h3><p style="color:var(--mut);line-height:1.7;font-size:15px">The assistant on this page answers questions about my services and prices instantly &mdash; a small taste of what your own customers would get, on your website, 24/7.</p><p style="margin-top:12px"><button class="btn red open-ai" type="button">Ask the assistant</button> <a class="btn ghost" href="/agents" style="margin-left:8px">See all 16 agents</a></p></div>
  <p style="margin-top:18px"><a class="btn ghost" href="/ai-agents">See my full AI Agents portfolio page &rarr;</a></p>
</section>''')

service_page('business-websites','Business Websites','$80','$80 / $120 / $240',
 'A business website built by me starts at $80 for a one-page launch site, $120 for a full business website, and $240 for the premium build &mdash; most are delivered in 3&ndash;7 days, with a fixed quote in writing before anything starts.',
 ['Modern, mobile-first design','Your content placed and formatted','WhatsApp button + contact form','Basic SEO setup (titles, descriptions, speed)','Revisions before launch','Launched on your domain, owned 100% by you'],
 'Schools, restaurants, clinics, shops and local services that need customers to find them, trust them, and tap one button to call or message. If your current site is slow, old, or missing, this is the fix.',
 [(1,'Free chat &amp; fixed quote','Tell me about your business on WhatsApp; you get scope, price and timeline in writing.'),
  (2,'Design, build &amp; review','I build your site and share a live preview. You give feedback; revisions are included.'),
  (3,'Launch &amp; handover','Your site goes live on your domain. You own everything, and support continues after launch.')],
 [('Case study: a complete website for a real school','/work/fg-school'),('See all my work','/work')],
 [('How fast will my website be ready?','Most business websites take 3&ndash;7 days. Your exact timeline is in the written quote.'),
  ('Can I update the site myself later?','Yes &mdash; I will show you what you can change, and I stay available in the support window for edits.'),
  ('Do you write the content?','Send me what you have (even rough notes and photos) and I shape it into clean page content.')],
 FIV_WEB)

service_page('web-apps','Web Apps & AI Tools','$95','$95 / $195 / $395 (MVP builds)',
 'A web app or AI tool MVP built by me starts at $95. Dashboards, booking systems, AI features like chat, vision and OCR &mdash; scoped in a fixed written quote, with a working prototype in days, not months.',
 ['Custom dashboard or tool, built around your workflow','AI features: chat, image/vision analysis, OCR, reports','User logins, data storage &amp; smart forms','Clean admin view for you','Deployed live, with a walkthrough','Support window after launch'],
 'Founders and businesses with a manual process to automate, or an idea to test with real users before spending big. An MVP proves the idea cheaply and quickly.',
 [(1,'Scope chat','We define the smallest useful version together &mdash; the features that prove the idea.'),
  (2,'Build &amp; demo','I build it and demo it live as it grows, so you steer it early.'),
  (3,'Launch &amp; learn','It goes live for real users; we improve it from real feedback.')],
 [('Case study: VisionDX Mega — 12 AI diagnostic tools','/work/visiondx-mega'),('Case study: AgriTwin — NASA data farm app','/work/agritwin')],
 [('What do I need to provide?','Your idea and any accounts/API keys the app depends on (I will tell you exactly which, and how to get them safely).'),
  ('Can the MVP grow later?','Yes &mdash; MVPs are built so features can be added in stages as your idea proves itself.'),
  ('Is my idea kept private?','Yes. Your idea and data stay between us; nothing is published without your say.')],
 FIV_MVP)

service_page('ai-video-ads','AI Video Ads','$45','$45 / $95 / $195',
 'An AI video ad for your brand starts at $45. Short-form videos for Reels, TikTok and Shorts &mdash; script, scenes, captions and your brand colours, delivered as ready-to-post files.',
 ['Short-form ad video (vertical, platform-ready)','Script &amp; scenes planned with you','Captions + your brand colours and logo','Music and voice options','Ready-to-post files (MP4)','Revision round included'],
 'Caf&eacute;s, restaurants, shops and online sellers who need content that sells &mdash; product demos, promos and offers &mdash; without a camera crew or a big budget.',
 [(1,'Send your product &amp; goal','Photos or clips of your product and what the ad should achieve.'),
  (2,'I produce the ad','Script, AI scenes, editing, captions and music &mdash; then a preview for your feedback.'),
  (3,'Post it everywhere','You get the final files, ready for Reels, TikTok and Shorts.')],
 [('My video portfolio — ECHO-7, caf&eacute; ads &amp; more','https://hamza-video-portfolio.vercel.app'),('See my development work','/work')],
 [('How long is each video?','Short-form: typically 15&ndash;30 seconds &mdash; the length that performs on Reels, TikTok and Shorts. Longer cuts are available on higher tiers.'),
  ('Can you match my brand style?','Yes &mdash; send your logo, colours and an example you like, and the ad follows them.'),
  ('Do you add voice?','Voice options are available; we pick the style together before production.')],
 FIV_VID)

# ================= AGENTS INDEX (15 agents) =================
def agent_card(n, emoji, name, tag, desc, linkhtml):
    return f'<div class="cnt"><h3>{emoji} {n}. {name}</h3><p><span class="tag">{tag}</span></p><p style="margin-top:10px">{desc}</p><p style="margin-top:12px">{linkhtml}</p></div>'

def agents_page():
    live = ''.join([
      agent_card(1,'🤖','Portfolio AI Assistant','LIVE — TRY IT NOW',
        'The assistant on this website. Ask it about services, prices or projects and it answers instantly &mdash; powered by a real AI brain (Gemini) with a built-in instant brain as backup.',
        '<button class="btn red open-ai" type="button">Ask it a question</button>'),
      agent_card(2,'📋','Business Enquiry Agent','LIVE — TRY IT NOW',
        'Takes a complete business enquiry step by step &mdash; what you need, your business, your name and contact &mdash; then hands it to Hamza on WhatsApp, ready for a fixed quote.',
        '<button class="btn red open-ai" type="button" data-start="quote">Start an enquiry</button>'),
      agent_card(3,'🔍','Website Check Agent','LIVE — TRY IT NOW',
        'Send your website link and it starts a free check: speed, mobile experience and SEO basics, with an honest short report back within 48 hours.',
        '<a class="btn red" href="/free-website-check">Check my website free</a>'),
    ])
    real = ''.join([
      agent_card(4,'💬','WhatsApp Health Triage Bot','REAL PROJECT',
        'Inside VisionDX Mega: patients talk in Urdu &mdash; typing or voice notes &mdash; and the bot triages them, checks red-flag symptoms (chest pain, breathing trouble) and offers the nearest clinic. Running on Twilio.',
        '<a href="/work/visiondx-mega" style="color:#ff6a4d;font-weight:700">See the real conversation &rarr;</a>'),
      agent_card(5,'🩺','AI Health Diagnostics Agent','REAL PROJECT',
        'VisionDX Mega&rsquo;s 12 AI diagnostic tools: report and image analysis, symptom checking, prescription OCR and drug verification against openFDA data.',
        '<a href="/work/visiondx-mega" style="color:#ff6a4d;font-weight:700">Case study &rarr;</a>'),
      agent_card(6,'🤟','Sign Language Agent','REAL PROJECT',
        'PakSign: Pakistani Sign Language becomes text and speech in real time from a normal phone camera &mdash; MediaPipe hand tracking, no special hardware.',
        '<a href="/work/paksign" style="color:#ff6a4d;font-weight:700">Case study &rarr;</a>'),
      agent_card(7,'🧑‍⚕️','Community Health Worker Agent','REAL PROJECT',
        'VisionDX&rsquo;s CHW mode: a guided assistant that helps health workers in the field run screenings and refer patients, designed for weak connections.',
        '<a href="/work/visiondx-mega" style="color:#ff6a4d;font-weight:700">Case study &rarr;</a>'),
      agent_card(8,'🛰️','Satellite Water Agent','REAL PROJECT',
        'AQUORA: satellite data turned into water monitoring for the Indus Basin &mdash; an agent that watches the river so people don&rsquo;t have to.',
        '<a href="/work" style="color:#ff6a4d;font-weight:700">See it in my work &rarr;</a>'),
      agent_card(9,'🌾','Farm Advisory Agent','REAL PROJECT',
        'AgriTwin: NASA satellite data turned into plain farm decisions &mdash; comparing crop-rotation strategies for Pakistani farmers. Built for NASA Space Apps 2026.',
        '<a href="/work/agritwin" style="color:#ff6a4d;font-weight:700">Case study &rarr;</a>'),
      agent_card(10,'🎙️','Voice Assistant Agent','REAL PROJECT',
        'A Windows voice assistant that listens, understands and acts &mdash; part of my agent experiments that feed into the business agents I ship.',
        '<a href="/ai-agents" style="color:#ff6a4d;font-weight:700">In the AI agents portfolio &rarr;</a>'),
      agent_card(11,'🎬','AI Video Ad Agent','REAL PROJECT',
        'My AI video pipeline: script, scenes, captions and brand styling turned into ready-to-post short-form ads for Reels, TikTok and Shorts.',
        '<a href="https://hamza-video-portfolio.vercel.app" target="_blank" rel="noopener" style="color:#ff6a4d;font-weight:700">Watch the videos &rarr;</a>'),
    ])
    biz = ''.join([
      agent_card(12,'🛎️','Customer Support Agent','FOR YOUR BUSINESS',
        'Answers your customers&rsquo; everyday questions instantly, 24/7, in your tone &mdash; trained on your services, prices and FAQs.',
        '<a href="/services/ai-agents" style="color:#ff6a4d;font-weight:700">Get this agent &rarr;</a>'),
      agent_card(13,'📅','Booking &amp; Appointment Agent','FOR YOUR BUSINESS',
        'Takes bookings and appointments while you work &mdash; or sleep &mdash; and confirms them with your customers automatically.',
        '<a href="/services/ai-agents" style="color:#ff6a4d;font-weight:700">Get this agent &rarr;</a>'),
      agent_card(14,'🎯','Lead Capture &amp; Follow-Up Agent','FOR YOUR BUSINESS',
        'Never loses an enquiry again: captures every lead, saves the details, and follows up so interested customers don&rsquo;t drift away.',
        '<a href="/services/ai-agents" style="color:#ff6a4d;font-weight:700">Get this agent &rarr;</a>'),
      agent_card(15,'📲','WhatsApp Business Agent','FOR YOUR BUSINESS',
        'Your business, answering on WhatsApp like my health bot does &mdash; enquiries, bookings and follow-ups on the app your customers already use. From $120.',
        '<a href="/services/ai-agents" style="color:#ff6a4d;font-weight:700">Get this agent &rarr;</a>'),
    ])
    pg = head('16 AI Agents — Live, Real &amp; Built for Business | DevTech Labs, Muhammad Hamza',
      'Sixteen AI agents by Muhammad Hamza: live agents on this website, real project agents (WhatsApp health triage, sign language, satellite water, farm advisory) and agents built for businesses.',
      '/agents')
    pg += page_hero('<a href="/">Home</a> / AI Agents', '16 AI <span class="grad">agents</span>',
      'Three kinds, one standard: every agent here is either live for you to try, a real project you can open, or an agent I build for businesses like yours.', '')
    pg += '''<section style="padding-top:10px">
  <div class="flagship">
    <div class="kicker">⭐ Flagship — the hardest build in the market</div>
    <h2 class="sec" style="font-size:clamp(28px,4vw,44px)">The Voice AI Receptionist</h2>
    <p class="sec-sub">Voice agents are the most valuable agents in the market right now — and the hardest to build well. Mine is live: tap through, allow the mic, and <b style="color:var(--txt)">talk to it</b>. It listens, thinks, and speaks its answers back.</p>
    <p style="margin-top:16px"><a class="btn red" href="/voice-agent">🎤 Talk to the Voice Agent</a></p>
  </div>
</section>'''
    pg += f'''<section style="padding-top:10px">
  <div class="kicker">Live — try them now</div>
  <h2 class="sec" style="font-size:clamp(28px,4vw,44px)">Working on this website</h2>
  <div class="count-grid">{live}</div>
</section>
<section style="padding-top:0">
  <div class="kicker">Real projects</div>
  <h2 class="sec" style="font-size:clamp(28px,4vw,44px)">Built, shipped, working</h2>
  <div class="count-grid">{real}</div>
</section>
<section style="padding-top:0">
  <div class="kicker">For your business</div>
  <h2 class="sec" style="font-size:clamp(28px,4vw,44px)">Agents I build for clients</h2>
  <div class="count-grid">{biz}</div>
  <p style="margin-top:26px"><a class="btn wa" href="{WA}" target="_blank" rel="noopener">Start yours on WhatsApp</a> <a class="btn ghost" href="/ai-agents" style="margin-left:10px">AI Agents portfolio page</a></p>
</section>'''
    pg += FOOTER
    open(BASE+'/agents.html','w').write(pg)
    print('agents page written', len(pg))

agents_page()


# ================= VOICE AGENT (flagship demo) =================
def voice_page():
    pg = head('Voice AI Receptionist — Talk to the Flagship Agent | DevTech Labs, Muhammad Hamza',
      'Talk out loud to Muhammad Hamza\'s flagship AI voice receptionist: it listens, answers questions about his services and prices, and speaks back. The hardest, most valuable agent in the 2026 market — live on this page.',
      '/voice-agent')
    pg += page_hero('<a href="/">Home</a> / <a href="/agents">AI Agents</a> / Voice Agent',
      'Talk to my <span class="grad">Voice Agent</span>',
      'This is the flagship — the hardest agent in the market, working live. Tap the mic, ask out loud, and it answers back in voice. Trained on a real business, the same agent answers a company&rsquo;s customers 24/7 and never misses one.', '')
    pg += '''<section style="padding-top:10px">
  <div class="voice-box">
    <div class="voice-status" id="vStatus">Tap the mic and ask out loud — try &ldquo;What are your prices?&rdquo;</div>
    <button id="vMic" class="v-mic" type="button" aria-label="Start talking">🎤</button>
    <div class="v-chips">
      <button class="v-chip" type="button" data-q="What are your prices?">💰 Prices</button>
      <button class="v-chip" type="button" data-q="What is an AI voice agent?">🤖 What is a voice agent?</button>
      <button class="v-chip" type="button" data-q="Tell me about the WhatsApp bot">💬 WhatsApp bot</button>
      <button class="v-chip" type="button" data-q="I want a website">🌐 I want a website</button>
      <button class="v-chip" type="button" data-q="How do I get a quote?">📋 Get a quote</button>
    </div>
    <div style="margin-top:14px"><button class="v-chip" id="vMute" type="button">🔊 Voice: ON</button></div>
    <form class="v-form" id="vForm"><input id="vText" type="text" placeholder="…or type a question here" autocomplete="off"><button class="btn red" type="submit">Ask</button></form>
    <div class="v-log" id="vLog"></div>
    <p class="v-note">Works best in Chrome on Android or PC, with mic permission allowed. No voice in your browser? Type instead — the agent still speaks its answers. Answers come from the same AI brain as the site assistant.</p>
  </div>
</section>
<section style="padding-top:0">
  <div class="kicker">Why this one</div>
  <h2 class="sec" style="font-size:clamp(28px,4vw,44px)">The hardest agent to build well</h2>
  <div class="count-grid">
    <div class="cnt"><h3>🎧 Real-time conversation</h3><p>It listens, understands, thinks and speaks in one live flow — and stops the moment you interrupt. Chat is easy; natural voice is not.</p></div>
    <div class="cnt"><h3>🧠 Trained on a real business</h3><p>It answers from real facts — services, prices, projects — not generic small talk. Swap in any client&rsquo;s business and it becomes their receptionist.</p></div>
    <div class="cnt"><h3>📞 Built to win customers</h3><p>Every answer moves the caller somewhere useful: a price, a case study, or a quote. That is what businesses actually pay for.</p></div>
  </div>
</section>
<section style="padding-top:0">
  <div class="kicker">The market, in numbers</div>
  <h2 class="sec" style="font-size:clamp(28px,4vw,44px)">Why voice, why now</h2>
  <div class="count-grid">
    <div class="cnt"><h3 style="font-size:34px">#1</h3><p><b style="color:var(--txt)">“AI receptionist” is the most-searched AI business service of 2026</b> — about 450,000 searches a month in the US alone, up 12,400% in a year (Rising Trends, 2026).</p></div>
    <div class="cnt"><h3 style="font-size:34px">32%</h3><p><b style="color:var(--txt)">of healthcare calls are missed</b> — 28% in legal, 14% in home services, 9% in real estate (CallRail). Every missed call is a customer lost to whoever picks up first.</p></div>
    <div class="cnt"><h3 style="font-size:34px">$4.64B</h3><p><b style="color:var(--txt)">virtual receptionist market in 2026</b>, heading to about $9B by 2033 — agencies charge $3,500–$7,000 to build one, plus monthly retainers.</p></div>
  </div>
</section>
<section style="padding-top:0">
  <div class="cta">
    <h2>Want this answering <span class="grad">your</span> business&rsquo;s calls?</h2>
    <p>I build voice agents as part of my AI agent service — trained on your services, your prices and your FAQs, connected to your WhatsApp. Packages from $120; voice builds quoted per business after a free chat.</p>
    <p style="margin-top:18px"><a class="btn wa" href="https://wa.me/923052353337?text=Hi%20Hamza%2C%20I%20want%20a%20voice%20agent%20for%20my%20business." target="_blank" rel="noopener">Start on WhatsApp</a> <a class="btn ghost" href="/agents" style="margin-left:10px">See all 16 agents</a></p>
  </div>
</section>
<script>
(function(){
  var SR=window.SpeechRecognition||window.webkitSpeechRecognition;
  var mic=document.getElementById('vMic'),statusEl=document.getElementById('vStatus'),log=document.getElementById('vLog'),
      form=document.getElementById('vForm'),input=document.getElementById('vText'),mute=document.getElementById('vMute');
  if(!mic) return;
  var voiceOn=true,listening=false,recog=null,hist=[];
  function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
  function fmt(s){var t=esc(s);t=t.replace(/\\*\\*([^*]+)\\*\\*/g,'<b>$1</b>');t=t.replace(/(https?:\\/\\/[^\\s<]+)/g,'<a href="$1" target="_blank" rel="noopener">$1</a>');return t.replace(/\\n/g,'<br>');}
  function plain(html){var d=document.createElement('div');d.innerHTML=html;return (d.textContent||'').replace(/\\s+/g,' ').trim();}
  function bubble(html,who){var d=document.createElement('div');d.className='v-msg '+who;d.innerHTML=html;log.appendChild(d);log.scrollTop=log.scrollHeight;return d;}
  function setStatus(t){statusEl.textContent=t;}
  var VRULES=[
   [/price|cost|how much|charge/, 'Here are Hamza\\'s starting prices. Business websites from $80. AI agents from $120. AI video ads from $45. And web app MVPs from $95. Every project gets a fixed quote in writing before it starts. Would you like a quote? Just say: get a quote.'],
   [/voice agent|receptionist|what can you do|what do you do/, 'I am a voice AI receptionist — the flagship agent Hamza builds for businesses. I listen, answer questions out loud, and point customers to the next step. For a business, an agent like me answers 24/7 and never misses a customer. Voice agents are the most in-demand agents of 2026, and Hamza builds them as part of his AI agent service, with packages from $120.'],
   [/whats ?app/, 'Hamza built a WhatsApp health triage bot for VisionDX Mega. Patients send voice notes in Urdu, and the bot triages them, checks danger symptoms like chest pain and breathing trouble, and offers the nearest clinic. You can read the real conversation on the VisionDX case study page.'],
   [/website/, 'Business websites start at $80, and most are live within 3 to 7 days. They are mobile-first, with a WhatsApp button and a contact form built in. Shall I take your enquiry? Say: get a quote.'],
   [/video/, 'AI video ads start at $45. That covers the script, the scenes, captions and your brand styling — ready for Reels, TikTok and Shorts.'],
   [/book|appointment|quote|start|order|hire/, 'Let us start your enquiry. Tap Get a quote under the Ask my AI button at the bottom of any page, answer 4 quick questions, and your enquiry lands on Hamza\\'s WhatsApp, ready for a fixed quote. Or message him directly on WhatsApp: plus 92 305 2353337.'],
   [/\\bwho\\b|hamza|about you/, 'Muhammad Hamza is a Computer Science student at IST Islamabad, and the founder of DevTech Labs. He builds websites, AI agents and apps, and he was a Top 12 finalist at Google AI Seekho 2026. I am his flagship demo — a voice agent you can talk to.'],
   [/project|portfolio|built|agents/, 'Hamza has 15 live projects — including VisionDX Mega, satellite water monitoring, a sign language translator, and an Android game with 200 stages — and 16 agents showcased on the agents page. This voice agent is the flagship.'],
   [/\\b(hello|hi|hey|salam|assalam)\\b/, 'Hello! I am Hamza\\'s voice receptionist. Ask me about prices, AI agents, websites, or his WhatsApp bot — and I will answer out loud.'],
   [/thank/, 'You are very welcome. If you would like your own voice agent like me, tap Get a quote, or WhatsApp Hamza any time.']
  ];
  var VDEF='I can talk about Hamza\\'s prices, AI agents, websites, video ads and projects. Try asking: what are your prices? Or say: get a quote.';
  function localBrain(q){var s=' '+q.toLowerCase()+' ';for(var i=0;i<VRULES.length;i++){if(VRULES[i][0].test(s))return VRULES[i][1];}return VDEF;}
  function brain(q){
    var ctrl=('AbortController' in window)?new AbortController():null;
    var to=ctrl?setTimeout(function(){ctrl.abort();},12000):null;
    return fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},signal:ctrl?ctrl.signal:undefined,body:JSON.stringify({message:q,history:hist})})
     .then(function(r){if(to)clearTimeout(to);if(!r.ok)throw new Error('x');return r.json();})
     .then(function(j){if(!j||!j.reply)throw new Error('x');hist.push({role:'user',text:q});hist.push({role:'model',text:j.reply});if(hist.length>12)hist=hist.slice(-12);return j.reply;})
     .catch(function(){if(to)clearTimeout(to);return localBrain(q);});
  }
  function speak(text){
    if(!voiceOn||!('speechSynthesis' in window))return;
    window.speechSynthesis.cancel();
    var u=new SpeechSynthesisUtterance(text);u.lang='en-US';u.rate=1.02;u.pitch=1;
    var vs=window.speechSynthesis.getVoices();
    for(var i=0;i<vs.length;i++){if(/^en/i.test(vs[i].lang)){u.voice=vs[i];if(/US/i.test(vs[i].lang))break;}}
    u.onend=function(){setStatus('Tap the mic and ask me something else.');};
    u.onerror=function(){setStatus('Tap the mic and ask me something else.');};
    setStatus('Speaking… tap the mic to interrupt.');
    window.speechSynthesis.speak(u);
  }
  function ask(q){
    if(!q)return;
    bubble(esc(q),'user'); setStatus('Thinking…');
    brain(q).then(function(ans){ var h=fmt(ans); bubble(h,'bot'); speak(plain(h)); });
  }
  function startListen(){
    if(listening&&recog){recog.stop();return;}
    if(window.speechSynthesis)window.speechSynthesis.cancel();
    if(!SR){setStatus('Voice input is not supported in this browser. Type your question below — I will still speak my answer.');input.focus();return;}
    recog=new SR();recog.lang='en-US';recog.interimResults=true;recog.continuous=false;
    recog.onstart=function(){listening=true;mic.classList.add('on');setStatus('Listening… speak now.');};
    recog.onresult=function(e){var fin='',inter='';for(var i=e.resultIndex;i<e.results.length;i++){if(e.results[i].isFinal)fin+=e.results[i][0].transcript;else inter+=e.results[i][0].transcript;}if(inter)setStatus('Hearing: '+inter);if(fin){ask(fin.trim());}};
    recog.onerror=function(e){if(e.error==='not-allowed'){setStatus('The mic is blocked. Please allow microphone access — or type your question below.');}else if(e.error!=='aborted'){setStatus('I did not catch that. Tap the mic and try again — or type below.');}};
    recog.onend=function(){listening=false;mic.classList.remove('on');};
    try{recog.start();}catch(e){}
  }
  mic.addEventListener('click',function(){ if(window.speechSynthesis&&window.speechSynthesis.speaking){window.speechSynthesis.cancel();setStatus('Tap the mic and ask me something.');return;} startListen(); });
  form.addEventListener('submit',function(e){e.preventDefault();var v=input.value.trim();if(!v)return;input.value='';ask(v);});
  document.querySelectorAll('.v-chip').forEach(function(b){ if(b.id==='vMute')return; b.addEventListener('click',function(){ask(b.dataset.q||b.textContent);}); });
  mute.addEventListener('click',function(){voiceOn=!voiceOn;mute.textContent=voiceOn?'🔊 Voice: ON':'🔇 Voice: OFF';if(!voiceOn&&window.speechSynthesis)window.speechSynthesis.cancel();if(voiceOn)setStatus('Voice on. Tap the mic and talk to me.');});
  if('speechSynthesis' in window){window.speechSynthesis.getVoices();}
  if(!SR){setStatus('This browser cannot hear voice (try Chrome). Type a question below — I will still speak my answers.');}
})();
</script>'''
    pg += FOOTER
    open(BASE+'/voice-agent.html','w').write(pg)
    print('voice page written', len(pg))

voice_page()


# ================= WORK INDEX =================
work_cards=[]
CASE_LINKS={0:'visiondx-mega',2:'paksign',3:'agritwin'}
for i,c in enumerate(cards):
    if i in CASE_LINKS:
        c=c.replace('<a class="l-git"', f'<a class="l-live" href="/work/{CASE_LINKS[i]}">Case study</a><a class="l-git"',1)
    work_cards.append(c)
more=open(BASE+'/.data/more.html').read() if _os.path.exists(BASE+'/.data/more.html') else open('/tmp/more.html').read()
wrk = head('Work — 15 Real Projects, Live | Muhammad Hamza, DevTech Labs',
  '15 real projects with live links: AI health platforms, satellite water monitoring, sign-language translation, games and client websites. Every card opens the real thing.',
  '/work')
wrk += page_hero('<a href="/">Home</a> / Work', 'Real projects, <span class="grad">live now</span>',
  'Fifteen featured builds &mdash; every card opens a live website, app or code repository. Four of them have full case studies: the problem, what I built, and the result.', 'work')
wrk += f'''<section style="padding-top:10px">
  <div class="filters">
    <button class="fbtn on" data-f="all">All projects</button>
    <button class="fbtn" data-f="health">AI &amp; Health</button>
    <button class="fbtn" data-f="climate">Climate &amp; Data</button>
    <button class="fbtn" data-f="games">Games &amp; Apps</button>
    <button class="fbtn" data-f="live">Live sites</button>
  </div>
  <div class="grid" id="grid">
    {chr(10).join(work_cards)}
  </div>
</section>
<section style="padding-top:0">
  <div class="kicker">More builds</div>
  <h2 class="sec">Also in the workshop</h2>
  <p class="sec-sub">Built and working &mdash; these two have code on GitHub, and their live demos need their backends running.</p>
  <div class="more-grid">
    {more}
  </div>
  <div class="cnt" style="margin-top:22px"><h3>All 33 repositories on GitHub</h3><p>Every project above, and more experiments, utilities and hackathon builds &mdash; all public, all mine.</p><p style="margin-top:10px"><a class="btn ghost" href="https://github.com/hamza0312615?tab=repositories" target="_blank" rel="noopener">Browse github.com/hamza0312615</a></p></div>
</section>'''
wrk += FOOTER
open(BASE+'/work.html','w').write(wrk)
print('work written', len(wrk))

# ================= CASE STUDIES =================
def case(slug, title, meta, h1, hero_img, alt, snaps, challenge, built, results, live=None, repo=None, nxt=None, nxtname=None, extra=''):
    schema=f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Article","headline":"{title}","author":{{"@type":"Person","name":"Muhammad Hamza"}},"url":"https://www.devtechlabs.xyz/work/{slug}"}}
</script>'''
    sn=''.join(f'<div class="snap"><div class="k">{k}</div><div class="v">{v}</div></div>' for k,v in snaps)
    links=''
    if live: links+=f'<a class="btn red" href="{live}" target="_blank" rel="noopener">Visit the live site</a> '
    if repo: links+=f'<a class="btn ghost" href="{repo}" target="_blank" rel="noopener">See the code</a> '
    pg=head(f'{title} — Case Study | Muhammad Hamza', meta, f'/work/{slug}', schema)
    pg+=page_hero(f'<a href="/">Home</a> / <a href="/work">Work</a> / Case study', h1, '', 'work')
    shot = f'<div class="case-shot"><img src="/assets/{hero_img}" alt="{alt}" loading="lazy"></div>' if hero_img else f'<a class="live-card" href="{live}" target="_blank" rel="noopener"><span class="lc-k">Live website</span><span class="lc-t">FG Public School Boys, Kharian Cantt</span><span class="lc-u">fg-public-school-kharian.vercel.app</span><span class="lc-b">Visit the live site \u2192</span></a>'
    pg+=f'''<section style="padding-top:0">
  {shot}
  <div class="snapshot">{sn}</div>
  <div class="case-body">
    <h2>The challenge</h2>{challenge}
    <h2>What I built</h2>{built}
    <h2>The result</h2>{results}
    <div class="cta" style="margin-top:26px">{links}</div>
    <p style="margin-top:30px"><a href="/work/{nxt}" style="color:#ff6a4d;font-weight:700">Next case study: {nxtname} &rarr;</a></p>
  </div>
</section>'''
    pg+=extra
    pg+=FOOTER
    open(f'{BASE}/work/{slug}.html','w').write(pg)
    print('case', slug, len(pg))

case('visiondx-mega','VisionDX Mega — AI Health Diagnostics',
 'Case study: VisionDX Mega, an AI health-diagnostics platform with 12 AI tools and a sign-language translator. Top 12 Finalist, Google AI Seekho 2026.',
 'VisionDX Mega: 12 AI health tools, <span class="grad">one platform</span>',
 'visiondx-mega.jpg','VisionDX Mega dashboard',
 [('Project','VisionDX Mega'),('My role','Designer &amp; developer'),('Stack','React &middot; FastAPI &middot; MediaPipe'),('Result','Top 12 &mdash; Google AI Seekho 2026')],
 '<p>In Pakistan, basic health screening often means long travel and long waits &mdash; and for deaf patients, even a simple consultation can fail at the first sentence. The challenge: build one platform that gives people fast, understandable first-step health guidance, in their own language, even on a weak connection.</p>',
 '<p>VisionDX Mega brings <b style="color:var(--txt)">12 AI diagnostic tools</b> together: image and report analysis, a symptom checker, OCR for prescriptions, and drug verification against openFDA data. Inside the same platform sits a full <b style="color:var(--txt)">Pakistani Sign Language translator</b> (MediaPipe hand tracking) and a <b style="color:var(--txt)">WhatsApp triage bot</b>, with a Community Health Worker mode and a <b style="color:var(--txt)">6-language interface</b> designed to keep working offline.</p>',
 '<p>VisionDX Mega reached the <b style="color:var(--txt)">national finals of Google AI Seekho 2026 (Top 12)</b> and finished <b style="color:var(--txt)">Top 10 in the GDG IST Innovators Challenge</b>. It is live, public, and still growing &mdash; the same engineering approach I bring to client web apps and AI tools.</p>',
 'https://visiondxmega.vercel.app','https://github.com/hamza0312615/VisionDX-Mega','paksign','PakSign — sign language, translated live',
 extra=f'''<section style="padding-top:0">
  <div class="kicker">The WhatsApp bot, in action</div>
  <h2 class="sec" style="font-size:clamp(28px,4vw,44px)">A real triage conversation</h2>
  <p class="sec-sub">From a live test of the VisionDX WhatsApp triage bot (Twilio Sandbox, May 2026). The patient speaks Urdu and sends voice notes and audio; the bot listens, checks the red-flag symptoms first, and offers to find the nearest clinic.</p>
  <div class="wa-chat">
    <div class="wa-head"><span class="wa-dot"></span> VisionDX Triage Bot <span class="wa-sub">WhatsApp &middot; Twilio Sandbox</span></div>
    <div class="wa-body">
      <div class="wa-msg bot"><p class="ur" dir="rtl" lang="ur">میں آپ کو صحت سے متعلق کسی بھی پریشانی کو سننے اور مدد کرنے کے لیے حاضر ہوں۔</p><p class="tr">&ldquo;I am here to listen to any health concern you have, and to help you.&rdquo;</p></div>
      <div class="wa-msg bot"><p class="ur" dir="rtl" lang="ur">آپ کو حال ہی میں کیا پریشان کر رہا ہے، اور آپ کب سے ایسا محسوس کر رہے ہیں؟</p><p class="tr">&ldquo;What has been troubling you recently &mdash; and since when have you been feeling this way?&rdquo;</p></div>
      <div class="wa-msg user"><p>🎙️ Voice note &middot; 0:03</p></div>
      <div class="wa-msg user"><p>🎧 Audio recording sent &middot; 0:22</p></div>
      <div class="wa-msg bot"><p class="ur" dir="rtl" lang="ur">میں دیکھ سکتا ہوں کہ آپ اپنے دل کی دھڑکن معمول سے زیادہ تیز ہونے سے پریشان ہیں۔</p><p class="tr">&ldquo;I can see you are worried that your heart is beating faster than usual.&rdquo;</p></div>
      <div class="wa-msg bot"><p class="ur" dir="rtl" lang="ur">کیا آپ مجھے بتا سکتے ہیں کہ کیا آپ اس تیز دھڑکن کے ساتھ سینے میں درد یا سانس لینے میں دشواری محسوس کر رہے ہیں؟</p><p class="tr">&ldquo;Can you tell me &mdash; with this fast heartbeat, do you also feel chest pain or difficulty breathing?&rdquo;</p></div>
      <div class="wa-msg bot"><p class="ur" dir="rtl" lang="ur">کیا آپ چاہتے ہیں کہ میں آپ کے نزدیک کا کلینک ڈھونڈ دوں؟</p><p class="tr">&ldquo;Would you like me to find a clinic near you?&rdquo;</p></div>
    </div>
  </div>
  <div class="count-grid" style="margin-top:26px">
    <div class="cnt"><h3>🎙️ Voice-first</h3><p>Patients can talk instead of type &mdash; the bot works from voice notes and audio, in Urdu.</p></div>
    <div class="cnt"><h3>🚨 Red-flag checks</h3><p>It asks the questions that matter &mdash; chest pain, breathing trouble &mdash; before anything else.</p></div>
    <div class="cnt"><h3>📍 A next step, offered</h3><p>Every conversation ends with a way forward: guidance, or the nearest clinic.</p></div>
  </div>
  <p style="margin-top:22px"><a class="btn red" href="/services/ai-agents">Get an agent like this for your business</a></p>
</section>''')

case('paksign','PakSign — Pakistani Sign Language Translator',
 'Case study: PakSign Live Translator — Pakistani Sign Language becomes text and speech in real time, using MediaPipe hand tracking.',
 'PakSign: sign language becomes <span class="grad">text &amp; speech</span>, live',
 'psl.jpg','PakSign live translator',
 [('Project','PakSign Translator'),('My role','Designer &amp; developer'),('Stack','MediaPipe Hands &middot; React'),('Modes','Alphabet + word signs')],
 '<p>Pakistan has a large deaf community, but almost no everyday tools that translate Pakistani Sign Language for hearing people. A deaf person at a clinic, a bank or a school office faces a wall of silence. The challenge: real-time translation that runs in a normal browser, on a normal phone camera.</p>',
 '<p>PakSign uses <b style="color:var(--txt)">MediaPipe hand tracking</b> to read hand shapes and movement, and turns them into <b style="color:var(--txt)">text and spoken words</b> &mdash; both single alphabet signs and full word signs. It needs no special hardware: open the page, allow the camera, and start signing.</p>',
 '<p>The translator is <b style="color:var(--txt)">live and public</b>, and its technology also lives inside VisionDX Mega, where it helps deaf patients communicate symptoms. It is the clearest example of what I build: AI that removes a real barrier for real people.</p>',
 'https://sign-translation-1fwu.vercel.app','https://github.com/hamza0312615/sign-language-translator','agritwin','AgriTwin — NASA data for farms')

case('agritwin','AgriTwin — NASA Satellite Data for Farms',
 'Case study: AgriTwin, built for NASA Space Apps Challenge 2026 by Team DevTech — NASA satellite data turned into plain farm decisions.',
 'AgriTwin: NASA data, <span class="grad">farm decisions</span>',
 'agritwin.jpg','AgriTwin farm dashboard',
 [('Event','NASA Space Apps 2026'),('Team','DevTech'),('Stack','Next.js &middot; NASA APIs'),('Challenge','Field Shift — farms &amp; NASA data')],
 '<p>Farmers across Pakistan plant and irrigate by habit and guesswork while free NASA satellite data &mdash; soil moisture, rainfall, vegetation health &mdash; sits unused, locked in formats no farmer can read. The NASA Space Apps challenge "Field Shift" asked: adapt farms with NASA data. My team had one hackathon weekend.</p>',
 '<p>AgriTwin takes a farmer&rsquo;s field location and turns satellite signals into <b style="color:var(--txt)">plain decisions</b>: where the soil is dry, where crops are stressed, and what to do next. The interface is built for non-technical users first &mdash; big, clear, and honest about what the data can and cannot say.</p>',
 '<p>AgriTwin was built and demoed for the <b style="color:var(--txt)">NASA Space Apps Challenge 2026, Islamabad</b>, under Team DevTech. It shows the same skill I sell: taking complex data and AI, and shipping a tool a busy person can actually use.</p>',
 None,None,'fg-school','FG Public School — a real client website')

case('fg-school','FG Public School Website — A Real Client Build',
 'Case study: a complete website for FG Public School Boys, Kharian Cantt — designed and built by Muhammad Hamza, live and in use.',
 'A complete website for a <span class="grad">real school</span>',
 'fg-school.jpg','FG Public School Boys Kharian Cantt — website homepage',
 [('Client','FG Public School Boys, Kharian Cantt'),('My role','Design &amp; build'),('Delivered','Complete multi-section website'),('Status','Live &amp; in use')],
 '<p>A school&rsquo;s website is its front door: parents check it before they visit, and students look for notices and pride in their school. FG Public School Boys, Kharian Cantt needed a proper online home &mdash; built from the school&rsquo;s own photographs and information.</p>',
 '<p>I designed and built the <b style="color:var(--txt)">complete website</b>: school introduction, academics, facilities, gallery and contact &mdash; using the school&rsquo;s real photos, structured so parents find what they need in seconds, on any phone.</p>',
 '<p>The site is <b style="color:var(--txt)">live and in use</b> today. This is what my business-website service delivers: a real client, a real launch, and a website the client owns.</p>',
 'https://fg-public-school-kharian.vercel.app',None,'visiondx-mega','VisionDX Mega — 12 AI health tools')

# ================= PRICING =================
FAQ_SCHEMA='''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"How do payments work?","acceptedAnswer":{"@type":"Answer","text":"Order through Fiverr or Upwork, where your payment stays protected until delivery, or agree milestones on WhatsApp. The fixed quote is agreed in writing before work starts."}},{"@type":"Question","name":"What if I need changes after launch?","acceptedAnswer":{"@type":"Answer","text":"Every package includes revision rounds before launch and a support window after it. Bigger changes later are quoted separately, again in writing."}},{"@type":"Question","name":"Are there any extra costs?","acceptedAnswer":{"@type":"Answer","text":"Your domain and any paid third-party services (for example premium plugins or API usage) are yours and paid by you directly. I will tell you about them in the quote before we start — no surprises."}},{"@type":"Question","name":"Can I start small and upgrade later?","acceptedAnswer":{"@type":"Answer","text":"Yes. Many clients start with a launch site or a starter agent and add more once it is working. Your build is made to grow."}}]}
</script>'''
pri = head('Pricing & Packages — Websites from $80, AI Agents from $120 | DevTech Labs',
  'Real package prices: business websites $80/$120/$240, AI agents $120/$250/$450, AI video ads $45/$95/$195. Fixed quote in writing, payment protected via Fiverr or Upwork.',
  '/pricing', FAQ_SCHEMA)
pri += page_hero('<a href="/">Home</a> / Pricing', 'Real prices, <span class="grad">in the open</span>',
  'No "contact us for pricing". These are my actual packages &mdash; the same ones listed in my Fiverr shop. Every project starts with a fixed quote in writing.', 'pricing')
pri += f'''<section style="padding-top:10px">
  <div class="pkg-grid">
    <div class="pkg">
      <h3>Business Website</h3>
      <div class="tier"><b>Launch &mdash; $80</b><span>One-page website &middot; contact form + WhatsApp button &middot; 3 days</span></div>
      <div class="tier"><b>Business &mdash; $120</b><span>Up to 5 pages &middot; WhatsApp/chat widget &middot; basic SEO setup &middot; 5 days</span></div>
      <div class="tier"><b>Premium &mdash; $240</b><span>Up to 10 pages &middot; booking or order form &middot; advanced SEO &middot; 30-day support &middot; 7 days</span></div>
      <div class="cta"><a class="btn red" href="{FIV_WEB}" target="_blank" rel="noopener">Order on Fiverr</a><a class="btn ghost" href="/services/business-websites">Details</a></div>
    </div>
    <div class="pkg hot">
      <span class="badge">MOST POPULAR</span>
      <h3>AI Agent</h3>
      <div class="tier"><b>Starter Agent &mdash; $120</b><span>Configured agent &middot; your FAQs loaded &middot; website connection</span></div>
      <div class="tier"><b>Business Agent &mdash; $250</b><span>+ bookings &amp; lead capture &middot; WhatsApp connection &middot; follow-ups</span></div>
      <div class="tier"><b>Custom Agent &mdash; $450</b><span>+ custom tools &amp; integrations &middot; multi-channel &middot; priority support</span></div>
      <div class="cta"><a class="btn red" href="{FIV_AGENT}" target="_blank" rel="noopener">Order on Fiverr</a><a class="btn ghost" href="/services/ai-agents">Details</a></div>
    </div>
    <div class="pkg">
      <h3>AI Video Ads</h3>
      <div class="tier"><b>Starter &mdash; $45</b><span>1 short video ad &middot; captions &middot; your branding</span></div>
      <div class="tier"><b>Growth &mdash; $95</b><span>3 video ads &middot; hooks &amp; scripts included &middot; platform versions</span></div>
      <div class="tier"><b>Brand Pack &mdash; $195</b><span>6 video ads &middot; full campaign set &middot; priority delivery</span></div>
      <div class="cta"><a class="btn red" href="{FIV_VID}" target="_blank" rel="noopener">Order on Fiverr</a><a class="btn ghost" href="/services/ai-video-ads">Details</a></div>
    </div>
  </div>
  <p class="sec-sub" style="margin-top:20px">Need a web app or an AI tool instead? MVP builds run <b style="color:var(--txt)">$95 / $195 / $395</b> &mdash; see <a href="/services/web-apps" style="color:#ff6a4d;font-weight:700">Web Apps &amp; AI Tools</a>. Prefer hourly? I&rsquo;m on Upwork at <b style="color:var(--txt)">$18/hour</b>.</p>
</section>
<section style="padding-top:0">
  <div class="kicker">How pricing works</div>
  <h2 class="sec">No surprises, ever</h2>
  <div class="steps" style="grid-template-columns:repeat(3,1fr)">
    <div class="step"><div class="n">1</div><h3>Fixed quote in writing</h3><p>Scope, timeline and exact price &mdash; agreed before any work starts. The price you approve is the price you pay.</p></div>
    <div class="step"><div class="n">2</div><h3>Protected payment</h3><p>Pay through Fiverr or Upwork, where your money stays protected until you approve the delivery.</p></div>
    <div class="step"><div class="n">3</div><h3>You own everything</h3><p>After final payment, the website, code, content and design are 100% yours. No lock-in.</p></div>
  </div>
  <div class="faq" style="margin-top:36px"><div class="kicker">Pricing questions</div><h2 class="sec" style="font-size:clamp(28px,4vw,44px)">Before you ask</h2>
  <details><summary>How do payments work?</summary><p>Order through Fiverr or Upwork, where your payment stays protected until delivery, or agree milestones on WhatsApp. The fixed quote is agreed in writing before work starts.</p></details>
  <details><summary>What if I need changes after launch?</summary><p>Every package includes revision rounds before launch and a support window after it. Bigger changes later are quoted separately, again in writing.</p></details>
  <details><summary>Are there any extra costs?</summary><p>Your domain and any paid third-party services (for example premium plugins or API usage) are yours and paid by you directly. I will tell you about them in the quote before we start &mdash; no surprises.</p></details>
  <details><summary>Can I start small and upgrade later?</summary><p>Yes. Many clients start with a launch site or a starter agent and add more once it is working. Your build is made to grow.</p></details></div>
</section>'''
pri += FOOTER
open(BASE+'/pricing.html','w').write(pri)
print('pricing written', len(pri))

# ================= ABOUT =================
abt = head('About Muhammad Hamza — Web Developer & AI Agent Builder, IST Islamabad',
  'Muhammad Hamza: CS student at IST Islamabad, founder of DevTech Labs, Top 12 Finalist at Google AI Seekho 2026. I build websites and AI agents for businesses, and AI systems for health, water and farms.',
  '/about')
abt += page_hero('<a href="/">Home</a> / About', 'The developer behind <span class="grad">DevTech Labs</span>',
  'I&rsquo;m Muhammad Hamza &mdash; a Computer Science student at the Institute of Space Technology (IST), Islamabad, who builds for real people: businesses that need customers, patients who need answers, farmers who need data they can use.', 'about')
abt += f'''<section style="padding-top:6px">
  <div class="about-grid">
    <div>
      <p><b style="color:var(--txt)">What I do for businesses:</b> websites and AI agents that answer customers, take bookings and follow up &mdash; the work on this site is my proof, from a live school website to complete service packages.</p>
      <p style="margin-top:14px"><b style="color:var(--txt)">What I build in competitions:</b> VisionDX Mega, my AI health-diagnostics platform (12 diagnostic tools, a Pakistani Sign Language translator, a WhatsApp triage bot, 6 languages) reached the <b style="color:var(--txt)">Top 12 of Google AI Seekho 2026</b> and the <b style="color:var(--txt)">Top 10 of the GDG IST Innovators Challenge</b>. AQUORA monitors Indus Basin water from satellite data; AgriTwin brought NASA data to farms at Space Apps 2026.</p>
      <p style="margin-top:14px"><b style="color:var(--txt)">How I work:</b> you talk directly with me &mdash; no agency layers. Fixed quote in writing, live previews while I build, and full ownership handed over at launch. I&rsquo;m also a Developer Advocate with GDG on Campus IST, and I ship Android games under DevTech Labs (Balloon Pop Deluxe on Google Play).</p>
      <div class="cta" style="margin-top:20px"><a class="btn wa" href="{WA}" target="_blank" rel="noopener">Work with me</a><a class="btn ghost" href="/work">See the projects</a></div>
    </div>
    <div class="portrait-wrap" style="max-width:340px"><img src="/assets/portrait.jpg" alt="Muhammad Hamza" loading="lazy"></div>
  </div>
  <div class="kicker" style="margin-top:44px">On the record</div>
  <h2 class="sec" style="font-size:clamp(28px,4vw,44px)">Credentials</h2>
  <div class="count-grid">
    <div class="cnt"><h3>\U0001F3C6 Google AI Seekho 2026</h3><p>Top 12 Finalist, nationally &mdash; VisionDX Mega.</p></div>
    <div class="cnt"><h3>\U0001F3C6 GDG IST Innovators Challenge</h3><p>Top 10 finish.</p></div>
    <div class="cnt"><h3>\U0001F680 NASA Space Apps 2026</h3><p>Team DevTech, Islamabad &mdash; AgriTwin.</p></div>
    <div class="cnt"><h3>\U0001F393 IST Islamabad</h3><p>BS Computer Science, class of 2029.</p></div>
    <div class="cnt"><h3>\U0001F4F1 Google Play developer</h3><p>DevTech Labs &mdash; Balloon Pop Deluxe, 200 stages.</p></div>
    <div class="cnt"><h3>\u2B50 Fiverr seller</h3><p>5-star rated website delivery; four services live.</p></div>
  </div>
  <div class="kicker" style="margin-top:44px">Toolbox</div>
  <h2 class="sec" style="font-size:clamp(28px,4vw,44px)">What I build with</h2>
  <div class="chips" style="margin-top:16px">
    <span class="chip">React &amp; Next.js</span><span class="chip">Python &amp; FastAPI</span><span class="chip">AI agents &amp; chatbots</span><span class="chip">MediaPipe &amp; computer vision</span><span class="chip">Kotlin &amp; Android</span><span class="chip">Satellite data &amp; GIS</span><span class="chip">AI video production</span><span class="chip">Supabase &amp; APIs</span>
  </div>
</section>'''
abt += FOOTER
open(BASE+'/about.html','w').write(abt)
print('about written', len(abt))

# ================= CONTACT =================
con = head('Contact Muhammad Hamza — Start Your Website or AI Agent Project',
  'Start your project: WhatsApp +92 305 2353337 or the contact form. You get a reply from me personally, and a fixed quote in writing before anything starts.',
  '/contact')
con += page_hero('<a href="/">Home</a> / Contact', 'Let&rsquo;s talk about <span class="grad">your project</span>',
  'One message is enough to start. Tell me what your business does and what you want the website or agent to do &mdash; I reply personally, usually the same day.', 'contact')
con += f'''<section style="padding-top:6px">
  <div class="kicker">What happens next</div>
  <div class="steps" style="grid-template-columns:repeat(3,1fr);margin-top:16px">
    <div class="step"><div class="n">1</div><h3>You message me</h3><p>WhatsApp is fastest, or use the form below. Two or three sentences about your business is plenty.</p></div>
    <div class="step"><div class="n">2</div><h3>You get a fixed quote</h3><p>Scope, timeline and exact price, in writing. No obligation &mdash; decide in your own time.</p></div>
    <div class="step"><div class="n">3</div><h3>I build, you launch</h3><p>Live previews while I build, revisions included, and full ownership at launch.</p></div>
  </div>
  <div class="contact-grid" style="margin-top:40px">
    <div>
      <div class="cbtns">
        <a class="btn wa" href="{WA}" target="_blank" rel="noopener">WhatsApp: +92 305 2353337</a>
        <a class="btn ghost" href="mailto:hamzarajpoot0312615@gmail.com">hamzarajpoot0312615@gmail.com</a>
        <a class="btn ghost" href="https://www.linkedin.com/in/muhammad-hamza-55368a3b4" target="_blank" rel="noopener">LinkedIn</a>
        <a class="btn ghost" href="https://github.com/hamza0312615" target="_blank" rel="noopener">GitHub</a>
      </div>
      <p class="fine">Based in Islamabad, Pakistan &mdash; working remotely with clients worldwide. Prefer a marketplace? Order through <a href="{FIV}" target="_blank" rel="noopener" style="color:#ff6a4d;font-weight:700">Fiverr</a>, where your payment stays protected until delivery.</p>
    </div>
    <form id="cform" method="POST" action="https://formsubmit.co/hamzarajpoot0312615@gmail.com">
      <input type="hidden" name="_subject" value="New project enquiry from www.devtechlabs.xyz">
      <input type="hidden" name="_template" value="table">
      <input type="hidden" name="_next" value="https://www.devtechlabs.xyz/contact?sent=1">
      <label>Your name<input name="name" required placeholder="e.g. Ahmed Khan"></label>
      <label>Your email<input type="email" name="email" required placeholder="you@example.com"></label>
      <label>About your project<textarea name="message" required placeholder="Your business, and what you want the website / agent to do..."></textarea></label>
      <button class="btn red" type="submit" id="sendBtn" style="width:100%">Send message</button>
      <p class="fine" id="fnote">Your message comes straight to my inbox. If sending from this page ever fails, WhatsApp always works.</p>
    </form>
  </div>
</section>'''
con += FOOTER
open(BASE+'/contact.html','w').write(con)
print('contact written', len(con))

# ================= FREE WEBSITE CHECK =================
aud = head('Free Website Check — Speed, Mobile & SEO Report in 48 Hours | DevTech Labs',
  'Already have a website? Get a free check: speed, mobile experience and SEO basics, with an honest short report within 48 hours. No obligation.',
  '/free-website-check')
aud += page_hero('<a href="/">Home</a> / Free Website Check', 'Get a <span class="grad">free check</span> of your website',
  'Send me your website link. I&rsquo;ll check its speed, how it looks and works on phones, and its SEO basics &mdash; then send you a short, honest report within 48 hours. Free, no obligation, no spam.', 'contact')
aud += f'''<section style="padding-top:6px">
  <div class="problems" style="margin-top:0">
    <div class="prob"><h3>\u26A1 Speed</h3><p>How fast your pages load &mdash; and what is slowing them down. Slow pages lose visitors before they even see your offer.</p></div>
    <div class="prob"><h3>\U0001F4F1 Mobile experience</h3><p>Most of your customers visit on a phone. I check buttons, text sizes, layout and whether contacting you is one tap away.</p></div>
    <div class="prob"><h3>\U0001F50D SEO basics</h3><p>Titles, descriptions and the basics Google needs to show your site to the right people.</p></div>
  </div>
  <div class="contact-grid" style="margin-top:36px">
    <div>
      <h3 style="font-size:20px;margin-bottom:10px">What you receive</h3>
      <p style="color:var(--mut);line-height:1.7;font-size:15px">A short written report: what is working, what is costing you customers, and what I would fix first &mdash; in plain words, not technical jargon. If you want me to fix it, you&rsquo;ll get a fixed quote. If not, the report is yours to keep.</p>
      <p style="color:var(--mut);line-height:1.7;font-size:15px;margin-top:12px">Prefer WhatsApp? Send your link there instead:</p>
      <div class="cta" style="margin-top:14px"><a class="btn wa" href="{WAAUDIT}" target="_blank" rel="noopener">Send my link on WhatsApp</a></div>
    </div>
    <form id="aform" method="POST" action="https://formsubmit.co/hamzarajpoot0312615@gmail.com">
      <input type="hidden" name="_subject" value="Free website check request">
      <input type="hidden" name="_template" value="table">
      <input type="hidden" name="_next" value="https://www.devtechlabs.xyz/free-website-check?sent=1">
      <label>Your name<input name="name" required placeholder="e.g. Ahmed Khan"></label>
      <label>Your website link<input name="website" required placeholder="https://yourwebsite.com"></label>
      <label>Your email (for the report)<input type="email" name="email" required placeholder="you@example.com"></label>
      <button class="btn red" type="submit" style="width:100%">Request my free check</button>
      <p class="fine" id="fnote">Your report arrives within 48 hours. Your details are used only to send it.</p>
    </form>
  </div>
</section>'''
aud += FOOTER
open(BASE+'/free-website-check.html','w').write(aud)
print('audit written', len(aud))

# ================= 404, vercel.json, sitemap, robots =================
nf = head('Page Not Found | Muhammad Hamza — DevTech Labs','This page does not exist. See my work or start a project instead.','/404')
nf += header('') + '''<div class="page-hero" style="text-align:center;padding-top:170px">
  <h1 class="page" style="margin:0 auto">This page took a wrong turn.</h1>
  <p class="sec-sub" style="margin:14px auto 0">The page you want is not here &mdash; but the good stuff is one click away.</p>
  <div class="cta" style="justify-content:center;margin-top:24px"><a class="btn red" href="/work">See my work</a><a class="btn ghost" href="/contact">Contact me</a><a class="btn ghost" href="/">Home</a></div>
</div>'''
nf += FOOTER
open(BASE+'/404.html','w').write(nf)

open(BASE+'/vercel.json','w').write('{\n  "cleanUrls": true,\n  "trailingSlash": false\n}\n')
pages=['','ai-agents','agents','voice-agent','services','services/ai-agents','services/business-websites','services/web-apps','services/ai-video-ads','work','work/visiondx-mega','work/paksign','work/agritwin','work/fg-school','pricing','about','contact','free-website-check']
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>https://www.devtechlabs.xyz/{p}</loc></url>\n' for p in pages)+'</urlset>\n'
open(BASE+'/sitemap.xml','w').write(sm)
open(BASE+'/robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: https://www.devtechlabs.xyz/sitemap.xml\n')
print('config files written')
