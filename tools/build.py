"""Builds the static getvybx.com site into the repo root.

Run from anywhere:  python3 tools/build.py            (writes next to this folder)
                    python3 tools/build.py /some/dir  (writes into /some/dir)

Brand rule: every visible "VYBX" becomes the compact wordmark (see logoize()).
Write {{PLAIN_VYBX}} for an approved plain-text exception, {{WHITE_WORDMARK}} for the white wordmark.
"""
import hashlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from herofx import hero_fx, FX_JS
from showcases import live_demo, engage_demo, connect_demo, DEMO_JS, ENGAGE_JS, CONNECT_JS

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)
COMPACT = "/assets/brand/compact/vybx-main-compact.png"
SIGNIN = "https://live.getvybx.com/sign-in"
CTA = "Schedule a Discovery Call"
# Public addresses (Google Workspace): business inquiries, general inquiries, technical support
EMAIL_BIZ, EMAIL_INFO, EMAIL_SUPPORT = "abdul@getvybx.com", "info@getvybx.com", "support@getvybx.com"
CSS_V = hashlib.md5(open(os.path.join(os.path.dirname(HERE), "assets", "site.css"), "rb").read()).hexdigest()[:8]
SWOOSH = '<svg viewBox="0 0 100 16" preserveAspectRatio="none" aria-hidden="true"><path d="M3 12 C 28 3, 66 1, 97 7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>'

LABEL_TODAY, LABEL_SOON, LABEL_ROADMAP = "Available Today", "Coming Soon", "On the Roadmap"


def live(extra=""):
    return f'<span class="lockup"{extra}><img src="{COMPACT}" alt="VYBX"><span class="live-word"><span>Live</span>{SWOOSH}</span></span>'


def mark(name, extra=""):
    return f'<span class="lockup"{extra}><img src="{COMPACT}" alt="VYBX"><span class="name">{name}</span></span>'


_VX = '<img class="vx" src="' + COMPACT + '" alt="VYBX">'
_VXL = '<span class="vx-live">' + _VX + '<span class="vx-l">Live</span></span>'


def logoize(html):
    head, sep, body = html.partition("</head>")

    def fix(m):
        t = m.group(1)
        if "VYBX" not in t:
            return m.group(0)
        t = t.replace("VYBX Live", "\x00").replace("VYBX", _VX).replace("\x00", _VXL)
        return ">" + t + "<"
    body = body.replace("{{PLAIN_VYBX}}", "\x01")
    parts = re.split(r"(<script[^>]*>.*?</script>|<style[^>]*>.*?</style>)", body, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r">([^<]+)<", fix, parts[i])
    out = "".join(parts).replace("\x01", "VYBX")
    out = out.replace("{{WHITE_WORDMARK}}", '<img class="vx vx-white" src="/assets/brand/compact/vybx-white-compact.png" alt="VYBX">')
    return head + sep + out


SOLUTIONS = [("/live/", "Live", "Events &amp; Destination Experiences"),
             ("/engage/", "Engage", "Membership &amp; Networking Engagement"),
             ("/connect/", "Connect", "Community Resources &amp; Support")]


def page(path, title, desc, body, current=None, noindex=False):
    def cur(h):
        return ' aria-current="page"' if h == current else ""
    sol_cur = ' aria-current="true"' if current in ("/live/", "/engage/", "/connect/") else ""
    dd = "".join(f'<a href="{h}"{cur(h)}><b>{n}</b><span>{t}</span></a>' for h, n, t in SOLUTIONS)
    mob_sol = (f'<a href="/live/">{live(chr(32) + "style=" + chr(34) + "font-size:24px" + chr(34))}<small>Events &amp; Destination Experiences</small></a>'
               f'<a href="/engage/">{mark("Engage", " style=" + chr(34) + "font-size:24px" + chr(34))}<small>Membership &amp; Networking Engagement</small></a>'
               f'<a href="/connect/">{mark("Connect", " style=" + chr(34) + "font-size:24px" + chr(34))}<small>Community Resources &amp; Support</small></a>')
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
{"<meta name=" + chr(34) + "robots" + chr(34) + " content=" + chr(34) + "noindex, follow" + chr(34) + ">" if noindex else "<link rel=" + chr(34) + "canonical" + chr(34) + " href=" + chr(34) + "https://www.getvybx.com" + path + chr(34) + ">"}
<meta property="og:site_name" content="VYBX">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://www.getvybx.com{path}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://www.getvybx.com/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://www.getvybx.com/og-image.png">
<meta name="theme-color" content="#0A0814">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,600&family=Kaushan+Script&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
<div class="wrap">
<a class="brand" href="/" aria-label="VYBX home"><img src="{COMPACT}" alt="VYBX" width="1200" height="328"></a>
<nav class="nav" aria-label="Main">
<div class="nav-dd" data-dd>
<button type="button" class="nav-dd-btn" aria-expanded="false" aria-controls="dd-solutions"{sol_cur}>Solutions<svg width="10" height="6" viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4" stroke="currentColor" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg></button>
<div class="nav-dd-menu" id="dd-solutions">{dd}</div>
</div>
<a href="/how-it-works/"{cur("/how-it-works/")}>How It Works</a>
<a href="/work/"{cur("/work/")}>Our Work</a>
<a href="/contact/"{cur("/contact/")}>Contact</a>
<a class="btn-outline" href="/contact/#call">{CTA}</a>
</nav>
<button class="menu-btn" type="button" aria-label="Open menu" aria-controls="menu" aria-expanded="false" data-menu-open>
<svg width="20" height="14" viewBox="0 0 20 14" aria-hidden="true"><path d="M1 1h18M1 7h18M1 13h18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" fill="none"/></svg>
</button>
</div>
</header>
<div class="mobile-menu" id="menu" data-open="false" role="dialog" aria-modal="true" aria-label="Menu">
<div class="top">
<a class="brand" href="/" aria-label="VYBX home"><img src="{COMPACT}" alt="VYBX" width="1200" height="328"></a>
<button class="menu-btn" type="button" aria-label="Close menu" data-menu-close style="display:inline-flex">
<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 2l12 12M14 2L2 14" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" fill="none"/></svg>
</button>
</div>
<nav aria-label="Mobile">
<p class="mm-h">Solutions</p>
{mob_sol}
<a href="/how-it-works/">How It Works</a>
<a href="/work/">Our Work</a>
<a href="/contact/">Contact</a>
<a href="/about/">About</a>
</nav>
<a class="btn" href="/contact/#call" style="display:flex;height:56px;margin-top:24px">{CTA}</a>
</div>
<main id="main">
{body}
</main>
<footer class="site-footer">
<div class="wrap">
<div class="who">
<img src="{COMPACT}" alt="VYBX">
<p>A d/b/a of Tayyab Group Inc. · Bristow, Virginia</p>
<p class="foot-mail"><a href="mailto:{EMAIL_INFO}">{EMAIL_INFO}</a> · Support: <a href="mailto:{EMAIL_SUPPORT}">{EMAIL_SUPPORT}</a></p>
<p style="margin-top:6px">© 2026 Tayyab Group Inc.</p>
</div>
<nav aria-label="Footer">
<a href="/live/">Live</a>
<a href="/engage/">Engage</a>
<a href="/connect/">Connect</a>
<a href="/how-it-works/">How It Works</a>
<a href="/work/">Our Work</a>
<a href="/about/">About</a>
<a href="/contact/">Contact</a>
<a href="/capability-statement.pdf">Capability statement (PDF)</a>
</nav>
</div>
</footer>
<script>
(function () {{
  var menu = document.getElementById('menu');
  var openBtn = document.querySelector('[data-menu-open]');
  var closeBtn = document.querySelector('[data-menu-close]');
  function set(open) {{
    menu.setAttribute('data-open', open ? 'true' : 'false');
    openBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    document.body.style.overflow = open ? 'hidden' : '';
    (open ? closeBtn : openBtn).focus();
  }}
  openBtn.addEventListener('click', function () {{ set(true); }});
  closeBtn.addEventListener('click', function () {{ set(false); }});
  menu.addEventListener('click', function (e) {{ if (e.target.closest('a')) set(false); }});
  document.addEventListener('keydown', function (e) {{ if (e.key === 'Escape' && menu.getAttribute('data-open') === 'true') set(false); }});
  var dd = document.querySelector('[data-dd]');
  if (dd) {{
    var b = dd.querySelector('button');
    function open(v) {{ dd.classList.toggle('open', v); if (v) dd.classList.remove('closed'); b.setAttribute('aria-expanded', v ? 'true' : 'false'); }}
    document.addEventListener('keydown', function (e) {{ if (e.key === 'Escape' && (dd.classList.contains('open') || dd.matches(':hover'))) {{ open(false); dd.classList.add('closed'); }} }});
    b.addEventListener('click', function (e) {{ e.stopPropagation(); open(!dd.classList.contains('open')); }});
    document.addEventListener('click', function (e) {{ if (!dd.contains(e.target)) open(false); }});
    dd.addEventListener('keydown', function (e) {{ if (e.key === 'Escape') {{ open(false); dd.classList.add('closed'); b.focus(); }} }});
    dd.addEventListener('mouseleave', function () {{ dd.classList.remove('closed'); }});
    dd.addEventListener('focusout', function (e) {{ if (!dd.contains(e.relatedTarget)) dd.classList.remove('closed'); }});
  }}
}})();
</script>
</body>
</html>
"""
    if path == "/":
        dest = os.path.join(OUT, "index.html")
    elif path.endswith(".html"):
        dest = os.path.join(OUT, path.strip("/"))
    else:
        dest = os.path.join(OUT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w").write(logoize(html))


# ---------------------------------------------------------------- shared pieces
def _li(items):
    return "".join(f"<li>{i}</li>" for i in items)


def faq(q, a):
    return f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>'


def avail(today=None, soon=None, roadmap=None):
    """Three-column honest availability block."""
    cols = []
    for label, cls, items in ((LABEL_TODAY, "today", today), (LABEL_SOON, "soon", soon), (LABEL_ROADMAP, "next", roadmap)):
        if items:
            cols.append(f'<div class="av-col"><p class="label {cls}">{label}</p><ul class="list">{_li(items)}</ul></div>')
    return '<div class="av-grid">' + "".join(cols) + "</div>"


STEPS = [("Discover", "We learn your goals, audiences, programs and what success looks like."),
         ("Configure", "We customize and brand your digital experience, load your content and set up your team."),
         ("Launch", "We prepare everything for go-live, test it with you and support your launch."),
         ("Manage", "We keep it running: technical support, maintenance, updates and the services we agree on.")]


def steps_block(intro=True):
    items = "".join(f'<li><span class="step-n">{i}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(STEPS, 1))
    return f'<ol class="steps steps4">{items}</ol>'


def closing(h="Let's talk about your community.", p="Tell us what you're planning. We'll set up a discovery call to understand your goals and show you what VYBX can deliver.", solution=""):
    q = f"?solution={solution}" if solution else ""
    return f"""<section class="closing">
<div class="wrap">
<h2>{h}</h2>
<p>{p}</p>
<a class="btn" href="/contact/{q}#call">{CTA}</a>
</div>
</section>"""


CREDS = """<section class="creds" aria-label="Company credentials">
<div class="wrap">
<div>
<ul>
<li><strong>NMSDC Certified</strong> Minority Business Enterprise</li>
<li><strong>Tayyab Group Inc.</strong> d/b/a VYBX</li>
<li>Built and supported in Prince William County, Virginia</li>
</ul>
<a class="text-link" href="/about/" style="font-size:15px">Company and credentials →</a>
</div>
</div>
</section>"""

# ---------------------------------------------------------------- Home
home = f"""
<section class="hero hero-home">
{hero_fx()}
<div class="wrap">
<p class="eyebrow eyebrow-tag">Connect with purpose</p>
<h1>We Build the Connections.<span class="grad">You Build the Community.</span></h1>
<p class="lede">{{{{WHITE_WORDMARK}}}} helps organizations bring people, places, and resources together through customized digital experiences. From setup to ongoing management, we handle the technology so you can focus on the people you serve.</p>
<div class="actions">
<a class="btn" href="/contact/#call">{CTA}</a>
<a class="btn-ghost" href="#solutions">Explore Our Solutions</a>
</div>
<p class="hero-proof"><span>Five active networking groups across three Northern Virginia organizations</span><span>NMSDC-certified MBE</span><span>Built and supported in Prince William County</span></p>
</div>
</section>
{FX_JS}

<section class="section sol3" id="solutions">
<div class="wrap">
<p class="eyebrow">Our solutions</p>
<h2>Three solutions. One managed service.</h2>
<div class="sol3-grid">
<a class="sol-card c-live" href="/live/"><span class="sol-media"><img src="/assets/home/live-card.webp" width="1800" height="720" alt="Illustration of a colorful outdoor festival with vendor tents, bunting and balloons" loading="lazy" decoding="async"><span class="sol-chip">Festival guide · Schedule · Map</span></span><h3 class="sname">Live</h3><p class="t">Events &amp; Destination Experiences</p><p class="d">For festivals, community events, towns, cities and tourism organizations. Help visitors find the schedule, vendors, food and local businesses, and get around with venue maps. Restaurant and attraction guides are planned.</p><span class="text-link">Explore Live →</span></a>
<a class="sol-card c-engage" href="/engage/"><span class="sol-media"><img src="/assets/engage/handshake.webp" width="480" height="270" alt="Two business people shaking hands over a table" loading="lazy" decoding="async"><span class="sol-chip">Check in · Who&#39;s here · Directory</span></span><h3 class="sname">Engage</h3><p class="t">Membership &amp; Networking Engagement</p><p class="d">For chambers of commerce, business associations and professional groups. Help members find each other, build relationships, share opportunities and stay engaged.</p><span class="text-link">Explore Engage →</span></a>
<a class="sol-card c-connect" href="/connect/"><span class="sol-media"><img src="/assets/engage/pantry.webp" width="480" height="270" alt="Jars of food staples on a pantry shelf" loading="lazy" decoding="async"><span class="sol-chip">Food · Housing · Clothing</span></span><h3 class="sname">Connect</h3><p class="t">Community Resources &amp; Support</p><p class="d">For nonprofits, local governments and coalitions. Help individuals and families find housing, food and clothing assistance, domestic violence support and other essential services.</p><span class="text-link">Explore Connect →</span></a>
</div>
<div class="insights-bar" id="insights"><h3 class="sname sname-sm">Insights</h3><span class="avail-tag">Planned</span><span class="d">Live and Engage include reporting today, such as check-in counts and meeting attendance. Combined reporting across all three solutions is planned.</span></div>
</div>
</section>

<section class="showcase showcase-live" aria-label="Sample VYBX Live visitor experience">
<div class="wrap">
<p class="showcase-intro">See a {{{{PLAIN_VYBX}}}} Live festival experience, from the visitor's side.</p>
{live_demo("hm")}
</div>
</section>

<section class="section managed">
<div class="wrap">
<div class="managed-head">
<p class="eyebrow">Managed service</p>
<h2>Your Platform. Our Expertise.</h2>
<p class="lede">You're not buying software and figuring it out alone. We work with you from the first conversation through launch, and we stay with you after it.</p>
</div>
{steps_block()}
<p class="managed-foot">Ongoing service, not just a software subscription. <a class="text-link" href="/how-it-works/">How it works →</a></p>
</div>
</section>

<section class="section serve">
<div class="wrap">
<h2>Built for the organizations that bring communities together.</h2>
<div class="serve-grid">
<div><h3>Local government &amp; destinations</h3><p>Towns, cities, tourism offices and downtown partnerships.</p></div>
<div><h3>Chambers &amp; associations</h3><p>Chambers of commerce, business associations and networking groups.</p></div>
<div><h3>Nonprofits &amp; coalitions</h3><p>Community service organizations and partner networks.</p></div>
<div><h3>Event organizers</h3><p>Festivals, conferences, expos and community events.</p></div>
</div>
</div>
</section>

{CREDS}
{closing()}
{DEMO_JS}{ENGAGE_JS}{CONNECT_JS}
"""
page("/", "VYBX — We Build the Connections. You Build the Community.",
     "VYBX helps organizations bring people, places and resources together through customized digital experiences, from setup to ongoing management.", home)

# ---------------------------------------------------------------- How It Works
how = f"""
<section class="page-hero">
<div class="wrap">
<p class="eyebrow">How it works</p>
<h1>Your Platform. Our Expertise.</h1>
<p class="lede">VYBX is a fully managed technology service. We work with your team to understand your needs, configure your platform, launch it and keep it running, so you can focus on your community.</p>
<div class="actions"><a class="btn" href="/contact/#call">{CTA}</a></div>
</div>
</section>

<section class="section how-steps">
<div class="wrap">
<div class="how-list">
<div class="how-item"><span class="step-n">1</span><div><h2>Discover</h2><p class="lede">We start by understanding your organization.</p>
<ul class="list">{_li(["Your goals, audiences and programs", "What you use today and what isn't working", "What success looks like, and how we'll measure it"])}</ul></div></div>
<div class="how-item"><span class="step-n">2</span><div><h2>Configure</h2><p class="lede">We build your experience around your brand and content.</p>
<ul class="list">{_li(["Your logo, colors and voice", "Your content: events, members, partners or resources", "The features that fit, switched on and set up", "Access for your team"])}</ul></div></div>
<div class="how-item"><span class="step-n">3</span><div><h2>Launch</h2><p class="lede">We get everything ready, test it with you and support go-live.</p>
<ul class="list">{_li(["A review with your team before anything goes public", "QR codes, links and launch materials", "A walkthrough so your staff feel confident"])}</ul></div></div>
<div class="how-item"><span class="step-n">4</span><div><h2>Manage</h2><p class="lede">We stay with you after launch.</p>
<ul class="list">{_li(["Hosting, maintenance and security updates", "Technical support for your team", "Content and configuration updates, as agreed", "Reporting reviews using available event and attendance reports", "Planning for your next event, season or program"])}</ul></div></div>
</div>
</div>
</section>

<section class="section split2">
<div class="wrap">
<div class="split2-grid">
<div class="panel"><h3>What we handle</h3><ul class="list">{_li(["The technology, setup and configuration", "Testing, launch preparation and support", "Ongoing maintenance and updates", "Technical questions from your team"])}</ul></div>
<div class="panel"><h3>What you focus on</h3><ul class="list">{_li(["Your members, visitors and community", "Your programs, events and partners", "Telling us what you need next"])}</ul></div>
</div>
</div>
</section>

<section class="section live-faq">
<div class="wrap">
<h2>Questions organizations ask.</h2>
{faq("Is this software we have to run ourselves?", "No. VYBX is a managed service. We configure, launch and maintain your platform, and your team uses it without needing technical staff.")}
{faq("How much does it cost?", "Pricing is customized to your scope, size and the services you need. We'll put together a proposal after our discovery call.")}
{faq("Which solution do we need?", "That's what the discovery call is for. Many organizations start with one solution, often an event or a member directory, and add more later on the same platform.")}
{faq("What happens after launch?", "We keep your platform running with technical support, maintenance and the updates we agree on, and we review your event and attendance reports with you.")}
</div>
</section>
{closing()}
"""
page("/how-it-works/", "How It Works — VYBX managed service", "Discover, configure, launch and manage: VYBX is a fully managed technology service, not just a software subscription.", how, current="/how-it-works/")

# ---------------------------------------------------------------- Solution pages
META = {
    "/live/": "Branded festival and event experiences on every visitor's phone: schedules, vendors, maps and check-in, set up and managed for you. No app to download.",
    "/engage/": "Meeting check-in, member directories, profiles, industry seats and attendance reporting for chambers and networking groups, set up and managed for you.",
    "/connect/": "Help people find food, housing, clothing and support services without signing in, starting with resource spotlights at VYBX Live events.",
}

def solution(path, title, lockup, kicker, h1, lede, serves, problems, demo, ux, today, soon, roadmap, impl, faqs, slug, extra=""):
    serves_html = "".join(f"<li>{s}</li>" for s in serves)
    prob_html = "".join(f'<div class="prob"><h3>{a}</h3><p>{b}</p></div>' for a, b in problems)
    impl_html = "".join(f'<li><span class="step-n">{i}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(impl, 1))
    faq_html = "".join(faq(q, a) for q, a in faqs)
    body = f"""
<section class="sol-hero">
<div class="wrap">
{lockup}
<p class="lh-kicker">{kicker}</p>
<h1>{h1}</h1>
<p class="lede">{lede}</p>
<div class="actions"><a class="btn" href="/contact/?solution={slug}#call">{CTA}</a><a class="btn-ghost" href="#experience">See the experience</a></div>
<ul class="serves">{serves_html}</ul>
</div>
</section>

<section class="section probs">
<div class="wrap">
<h2>What it solves.</h2>
<div class="prob-grid">{prob_html}</div>
</div>
</section>

<section class="section demo-sec" id="experience">
<div class="wrap">
<h2>What the experience looks like.</h2>
<p class="lede">{ux}</p>
{demo}
</div>
</section>

<section class="section">
<div class="wrap">
<h2>What's available.</h2>
<p class="lede">We only call something available when it's running in production today.</p>
{avail(today, soon, roadmap)}
</div>
</section>

<section class="section">
<div class="wrap">
<h2>How we implement and manage it.</h2>
<ol class="steps steps4">{impl_html}</ol>
<p class="managed-foot">Pricing is customized to your scope. <a class="text-link" href="/how-it-works/">How our managed service works →</a></p>
</div>
</section>
{extra}
<section class="section live-faq">
<div class="wrap">
<h2>Questions.</h2>
{faq_html}
</div>
</section>
{closing("See it for your organization.", "Request a demonstration and we'll walk you through the experience with your goals in mind.", slug)}
{DEMO_JS}{ENGAGE_JS}{CONNECT_JS}
"""
    page(path, title, META[path], body, current=path)


# ---- VYBX Live (production audit: vibe-events main 99b5607, Dec 8 2026)
START_FORM_SECTION = """
<section class="section live-pilot" id="start"><span id="pilot"></span>
<div class="wrap pilot-grid">
<div class="pilot-copy">
<h2>Start your event.</h2>
<p class="lede">Tell us about your event. We'll follow up with next steps and a customized quote, then our team works with you to prepare it, so you're ready on event day.</p>
<p class="label today">Implementation support included</p>
<ul class="list">""" + _li(["Event preparation with our team", "Guest list, vendor and schedule import", "Event page, branding and features configured for your event", "Organizer access set up for your team", "Check-in readiness: your QR codes and a walkthrough before event day"]) + """</ul>
<p class="pilot-price">Pricing is customized to your event's size and requirements. Nothing is published until we've set it up together.</p>
</div>
{FORM}
</div>
</section>"""


def lead_form(kind):
    """kind = 'event' (VYBX Live inquiry) or 'discovery' (discovery call)."""
    common = """<input type="hidden" name="elapsed" value=""><input type="hidden" name="sid" value="">
<div class="hp" aria-hidden="true"><label>Leave this field empty<input type="text" name="vx_hp" value="" tabindex="-1" autocomplete="off" data-lpignore="true" data-1p-ignore data-form-type="other"></label></div>
<p class="form-h">Your contact information</p>
<div class="f2"><label><span class="lt">Name</span><input name="name" required maxlength="120" autocomplete="name"></label><label><span class="lt">Organization</span><input name="organization" required maxlength="160" autocomplete="organization"></label></div>
<div class="f2"><label><span class="lt">Email</span><input type="email" name="email" required maxlength="200" autocomplete="email"></label><label><span class="lt">Phone <span class="opt">(optional)</span></span><input type="tel" name="phone" maxlength="40" autocomplete="tel"></label></div>"""
    if kind == "event":
        fields = """<p class="form-h">Your event</p>
<label><span class="lt">Event name</span><input name="event_name" required maxlength="160"></label>
<div class="f2"><label><span class="lt">Approximate date</span><input name="event_date" required maxlength="80" placeholder="e.g. May 2027"></label>
<label><span class="lt">Expected attendance</span><select name="attendance" required><option value="">Choose one</option><option>Under 100</option><option>100–500</option><option>500–2,000</option><option>2,000+</option></select></label></div>
<div class="f2"><label><span class="lt">Venue <span class="opt">(optional)</span></span><input name="venue" maxlength="160"></label>
<label><span class="lt">Guest list <span class="opt">(optional)</span></span><select name="guest_list"><option value="">Choose one</option><option>Yes, in a spreadsheet</option><option>Not yet</option><option>Not sure</option></select></label></div>"""
        btn, req = "Send event details", "['name','organization','email','event_name','event_date','attendance']"
    else:
        fields = """<p class="form-h">How can we help?</p>
<label><span class="lt">Which solution are you interested in?</span><select name="solution" required><option value="">Choose one</option><option value="live">VYBX Live: events &amp; destination experiences</option><option value="engage">VYBX Engage: membership &amp; networking</option><option value="connect">VYBX Connect: community resources</option><option value="unsure">Not sure yet</option></select></label>
<label><span class="lt">What would you like to accomplish? <span class="opt">(optional)</span></span><textarea name="goals" rows="3" maxlength="2000"></textarea></label>
<label><span class="lt">Best days and times for a call <span class="opt">(optional)</span></span><input name="availability" maxlength="160" placeholder="e.g. Tue or Thu afternoons"></label>"""
        btn, req = "Request a discovery call", "['name','organization','email','solution']"
    js = """<script>(function(){
var f=document.querySelector('.lead-form');if(!f)return;
var t0=Date.now();f.elements.sid.value=Math.random().toString(36).slice(2)+t0.toString(36);
var sol=(location.search.match(/[?&]solution=(live|engage|connect)/)||[])[1];if(sol&&f.elements.solution)f.elements.solution.value=sol;
var st=f.querySelector('.form-status'),btn=f.querySelector('button[type=submit]'),label=btn.textContent;
if(/[?&]form=error/.test(location.search)){st.textContent="Something went wrong. Please try again or email abdul@getvybx.com.";st.className='form-status err';}
function clearErr(){f.querySelectorAll('[aria-invalid]').forEach(function(el){el.removeAttribute('aria-invalid');});f.querySelectorAll('.f-err').forEach(function(el){el.remove();});}
function showErr(name,msg){var el=f.elements[name];if(!el)return;el.setAttribute('aria-invalid','true');var p=document.createElement('span');p.className='f-err';p.textContent=msg;el.insertAdjacentElement('afterend',p);}
f.addEventListener('submit',function(e){
  e.preventDefault();clearErr();
  var bad=false;REQ.forEach(function(n){var el=f.elements[n];if(el&&!el.value.trim()){showErr(n,'Required');bad=true;}});
  if(f.elements.email.value&&!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(f.elements.email.value)){showErr('email','Please enter a valid email address.');bad=true;}
  if(bad){st.textContent='Please fill in the highlighted fields.';st.className='form-status err';return;}
  f.elements.elapsed.value=String(Date.now()-t0);btn.disabled=true;btn.textContent='Sending…';st.textContent='';st.className='form-status';
  fetch(f.action,{method:'POST',headers:{'Accept':'application/json','Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()})
  .then(function(r){return r.json().catch(function(){return {ok:false};});})
  .then(function(j){
    if(j.ok){location.href='/thanks/?k='+f.elements.kind.value;return;}
    if(j.errors)Object.keys(j.errors).forEach(function(k){showErr(k,j.errors[k]);});
    st.textContent=j.error||'Something went wrong. Please email abdul@getvybx.com.';st.className='form-status err';
    btn.disabled=false;btn.textContent=label;
  })
  .catch(function(){st.textContent='Network error. Please try again or email abdul@getvybx.com.';st.className='form-status err';btn.disabled=false;btn.textContent=label;});
});
})();</script>""".replace("REQ", req)
    return f"""<form class="lead-form" action="/api/lead" method="POST" novalidate>
<input type="hidden" name="kind" value="{kind}">
{common}
{fields}
<p class="form-status" role="status" aria-live="polite"></p>
<button class="btn" type="submit">{btn}</button>
<p class="form-note">We'll reply to set up next steps. We only use your details to follow up with you.</p>
</form>
{js}"""


solution(
    "/live/", "VYBX Live — Events & Destination Experiences", live(), "Events &amp; Destination Experiences",
    "Help every visitor find what makes your event, and your community, worth exploring.",
    "One branded experience on every visitor's phone for your festival or community event: what's on, which vendors and local businesses to visit, where to find food and how to get around the venue. Restaurant and attraction guides for towns and destinations are planned. No app to download. We set it up, launch it with you and keep it running.",
    ["Festivals &amp; community events", "Conferences &amp; expos", "Towns &amp; cities", "Tourism &amp; destination organizations"],
    [("Visitors miss what's there", "Schedules, vendors and attractions are scattered across flyers, social posts and signs."),
     ("Check-in slows everyone down", "Lines at the gate, paper lists and no clear count of who came."),
     ("Local businesses go unseen", "Vendors, sponsors and nearby shops don't get the visibility they paid or hoped for."),
     ("No proof of impact", "Organizers, sponsors and funders ask what happened, and there's little to show them.")],
    live_demo("lv"),
    "This is what your visitors see on their phones: a welcome, today's schedule, vendors and food, a map, and, in the future, attractions and a digital passport.",
    ["Branded event pages with photo banners", "Registration ahead, with no account required", "QR check-in, group check-in and quick walk-in registration", "Door list for staff on site",
     "Schedules and venue maps with booths and zones", "Directory of nonprofits, businesses and vendors", "Sponsor recognition", "Updates from organizers, event search and help",
     "\"Find help today\" community resource spotlight", "Opt-in attendee directory, profiles and saved connections", "Registration, check-in and impact figures", "Guest list import and export"],
    None,
    ["Restaurant and attraction guides for destinations", "Interactive wayfinding", "Digital passports with check-ins, points and rewards", "Ticketing and sponsor payments", "Reminder emails", "Offline check-in"],
    [("Discover", "We learn about your event or destination, your audiences, vendors and goals."),
     ("Configure", "We brand your experience and load your schedule, vendors, map and content."),
     ("Launch", "We test it with your team and prepare QR codes and signs for event day."),
     ("Manage", "We handle the technology before, during and after, and review the results with you.")],
    [("Do visitors need to download an app?", "No. VYBX Live runs in the web browser on any phone."),
     ("Can walk-ins check in?", "Yes. Registered guests check in by QR, groups can check in together, and walk-ins can register on the spot."),
     ("Can it cover more than one event?", "Yes. Events run on the same platform, so returning visitors and partners carry over from one to the next."),
     ("What does it cost?", "Pricing is customized to your event's size and requirements. Tell us about it and we'll send a quote.")],
    "live",
    extra=START_FORM_SECTION.replace("{FORM}", lead_form("event")))

solution(
    "/engage/", "VYBX Engage — Membership & Networking Engagement", mark("Engage"), "Membership &amp; Networking Engagement",
    "Give members a reason to stay connected all year.",
    "Members check in at meetings, see who's in the room, and find the right people through profiles that say who they want to meet and who they refer. We configure it around your organization and manage it for you.",
    ["Chambers of commerce", "Business associations", "Networking groups", "Professional organizations"],
    [("Members don't know each other", "Directories are out of date PDFs, so members can't find the right people."),
     ("Value is hard to see", "Members renew when they can see what membership did for them."),
     ("Engagement fades between events", "Relationships start at an event and stall the week after."),
     ("Leaders lack a clear picture", "It's hard to see who attends and who needs a follow-up.")],
    engage_demo("en") + '<div class="proof-strip"><p class="proof-h">Built for real networking communities.</p><p>VYBX Engage currently supports five active networking groups across three Northern Virginia organizations.</p></div>',
    "Follow a member through a networking breakfast: check in, see who's here, search the directory and open a profile to see who they want to meet.",
    ["Meeting and guest check-in", "Who's here", "Member directories and profiles", "Industry seats", "Referral preferences and desired introductions", "Announcements and events", "Staff dashboards and attendance reporting"],
    None,
    ["Member-to-member messaging", "Referral tracking", "Engagement reporting with VYBX Insights", "Membership applications, tiers and renewals"],
    [("Discover", "We learn how your members meet and connect today, and what your leadership wants to see."),
     ("Configure", "We set up your groups, directory, profile fields, categories, industry seats and branding, and import your members."),
     ("Launch", "We prepare your room QR codes and check-in screen, and show staff how to manage it."),
     ("Manage", "We maintain the platform, support your staff and help you keep member profiles current.")],
    [("How do members check in?", "At each meeting, members scan the room QR code and tap their name. Visitors check in as guests so the host can follow up."),
     ("Can it handle more than one group?", "Yes. Organizations can run several groups, each with its own meetings, members and industry seats."),
     ("Can we import our current member list?", "Yes. We import your members as part of setup."),
     ("What does it cost?", "Pricing is customized to your organization's size and needs. We'll put together a proposal after our discovery call.")],
    "engage")

solution(
    "/connect/", "VYBX Connect — Community Resources & Support", mark("Connect"), "Community Resources &amp; Support",
    "Make help easy to find, without signing in.",
    "A searchable guide that helps individuals and families find housing, food and clothing assistance, domestic violence support and other essential services, with no account needed to browse. We build it with your partners and keep it up to date.",
    ["Nonprofits", "Local governments", "Community coalitions", "Community service organizations"],
    [("Help is hard to find", "Resource lists are scattered, outdated or buried in PDFs."),
     ("People hesitate to ask", "Sign-ups and personal questions keep people from looking for help."),
     ("Information goes stale", "Hours, eligibility and contacts change, and lists fall behind."),
     ("Funders want to see reach", "Partners need to show how many people their services reached.")],
    connect_demo("cn"),
    "Follow a neighbor looking for help: choose what they need, search, open an organization to see when and where to go, and save it for later, all without signing in.",
    ["\"Find help today\" resource spotlight at VYBX Live events", "Organization profiles with what each partner offers", "Saved resources in the visitor's phone browser for that event, with no account"],
    None,
    ["Year-round searchable resource directories", "Service categories, eligibility and access information", "QR-powered resource guides", "Partner-managed updates and administration", "Usage and impact reporting with VYBX Insights"],
    [("Discover", "We learn who you serve, your partner network and any privacy or safety needs."),
     ("Configure", "We organize your resources into clear categories and set up partner information."),
     ("Launch", "We test with your team and prepare QR codes and printed guides."),
     ("Manage", "We keep information current with your partners and support your staff.")],
    [("Do people need to sign up?", "No. Anyone can use the guide without an account."),
     ("How do you handle sensitive services?", "For services such as domestic violence support, people can browse without an account, and we work with your partners on the safety features that fit, such as a quick exit."),
     ("Is VYBX Connect available now?", "The resource spotlight inside VYBX Live events is available today. The year-round resource guide is in development, and we're looking for partners to shape it."),
     ("What does it cost?", "Pricing is customized to your scope. We'll put together a proposal after our discovery call.")],
    "connect")

# ---------------------------------------------------------------- Our Work / Demos
work = f"""
<section class="page-hero">
<div class="wrap">
<p class="eyebrow">Our work</p>
<h1>See what VYBX can deliver.</h1>
<p class="lede">Explore interactive sample experiences for each solution. They use fictional organizations and are clearly labeled. Features marked Concept are planned, not yet available. Real projects will appear here with our partners' permission.</p>
</div>
</section>
<section class="section demo-sec">
<div class="wrap">
{live()}
<h2 class="demo-h">A festival, from the visitor's side.</h2>
{live_demo("wk1")}
<a class="text-link" href="/live/">More about VYBX Live →</a>
</div>
</section>
<section class="section demo-sec">
<div class="wrap">
{mark("Engage")}
<h2 class="demo-h">A networking breakfast, from the member's side.</h2>
{engage_demo("wk2")}
<a class="text-link" href="/engage/">More about VYBX Engage →</a>
</div>
</section>
<section class="section demo-sec">
<div class="wrap">
{mark("Connect")}
<h2 class="demo-h">Finding help, from the neighbor's side.</h2>
{connect_demo("wk3")}
<a class="text-link" href="/connect/">More about VYBX Connect →</a>
</div>
</section>
{closing("Want to see it with your content?", "We'll walk you through a demonstration built around your organization.")}
{DEMO_JS}{ENGAGE_JS}{CONNECT_JS}
"""
page("/work/", "Our Work & Demos — VYBX", "Try interactive sample experiences for VYBX Live, Engage and Connect, with a fictional festival, networking group and community resource guide.", work, current="/work/")

# ---------------------------------------------------------------- Contact
contact = f"""
<section class="page-hero">
<div class="wrap">
<p class="eyebrow">Contact</p>
<h1>{CTA}.</h1>
<p class="lede">Tell us a little about your organization and what you'd like to accomplish. We'll reply to set up a time to talk.</p>
</div>
</section>
<section class="section" id="call">
<div class="wrap pilot-grid">
<div class="pilot-copy">
<h2>What to expect.</h2>
<ul class="list">{_li(["A conversation about your goals, audiences and timeline", "A look at the solution that fits, with a live demonstration", "A customized proposal, if it's a good fit"])}</ul>
<div class="facts" style="margin-top:32px">
<div><h3>Discovery calls &amp; business inquiries</h3><p>Abdul Tayyab, Founder<br><a class="text-link" href="mailto:{EMAIL_BIZ}">{EMAIL_BIZ}</a></p></div>
<div><h3>General inquiries</h3><p><a class="text-link" href="mailto:{EMAIL_INFO}">{EMAIL_INFO}</a></p></div>
<div><h3>Technical support</h3><p><a class="text-link" href="mailto:{EMAIL_SUPPORT}">{EMAIL_SUPPORT}</a></p></div>
</div>
<p class="org-signin">Already an organizer? <a href="{SIGNIN}">Sign in</a></p>
</div>
{lead_form("discovery")}
</div>
</section>
"""
page("/contact/", "Schedule a Discovery Call — VYBX", "Schedule a discovery call with VYBX. Tell us about your organization and goals, and we'll show you how Live, Engage or Connect could work for you.", contact, current="/contact/")

# ---------------------------------------------------------------- Thanks
thanks = """
<section class="hero">
<div class="wrap">
<h1>Thanks, we've got it.</h1>
<p class="lede">We'll reply soon to set up next steps.</p>
<div class="actions"><a class="btn" href="/">Back to home</a><a class="btn-ghost" href="/work/">Explore the demos</a></div>
</div>
</section>
"""
page("/thanks/", "Thanks — VYBX", "Thanks for reaching out. We'll reply soon to set up next steps.", thanks, noindex=True)

# ---------------------------------------------------------------- About
about = f"""
<section class="page-hero">
<div class="wrap">
<p class="eyebrow">About VYBX</p>
<h1 style="margin-top:0">Built locally for the organizations that bring communities together.</h1>
<p class="lede">VYBX helps organizations bring people, places and resources together through customized digital experiences, delivered as a fully managed service. It's built and supported in Prince William County, Virginia.</p>
</div>
</section>
<section class="section">
<div class="wrap">
<div class="panel">
<div class="facts">
<div><h3>Company</h3><p>Tayyab Group Inc. d/b/a VYBX<br><span class="quiet">VYBX is a registered d/b/a of Tayyab Group Inc.</span></p></div>
<div><h3>Founder</h3><p>Abdul Tayyab<br><span class="quiet">Bristow, Virginia</span></p></div>
<div><h3>Certification</h3><p>Minority Business Enterprise (MBE), certified by NMSDC through the Capital Region MSDC<br><span class="quiet">Certificate CR100001783 · Certified October 8, 2026 · Valid through October 31, 2027</span></p></div>
<div><h3>Government identifiers</h3><p>UEI JEYHEFTWCAD9<br>CAGE 17M97</p></div>
<div><h3>Founder's community roles</h3><p>Leadership Prince William, current class<br>Prince William Chamber of Commerce Ambassador</p></div>
<div><h3>Capability statement</h3><p><a class="text-link" href="/capability-statement.pdf">Download the one-page PDF →</a></p></div>
</div>
<p class="note">Listing a certification or community role does not imply endorsement by that organization.</p>
</div>
</div>
</section>
{closing()}
"""
page("/about/", "About VYBX — Tayyab Group Inc. d/b/a VYBX", "VYBX is a registered d/b/a of Tayyab Group Inc., an NMSDC certified Minority Business Enterprise in Prince William County, Virginia.", about, current="/about/")

# ---------------------------------------------------------------- 404
nf = """
<section class="hero">
<div class="wrap">
<p class="eyebrow">Page not found</p>
<h1>This page wandered off.</h1>
<p class="lede">The page you're looking for isn't here. Let's get you back on track.</p>
<div class="actions"><a class="btn" href="/">Go to the homepage</a></div>
</div>
</section>
"""
page("/404.html", "Page not found — VYBX", "The page you're looking for isn't here.", nf, noindex=True)
print("built")
