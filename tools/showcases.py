# Interactive sample experiences for getvybx.com (pure HTML/CSS + a tiny tab script).
# All names, places and numbers are fictional. Features that are not built yet carry a
# "Concept" tag; everything else matches the VYBX production apps as of Dec 2026.

CONCEPT = '<span class="dm-concept">Concept</span>'

def _tabs(prefix, tabs):
    btns = []
    for i, (key, label, concept) in enumerate(tabs):
        sel = "true" if i == 0 else "false"
        c = ' <span class="dm-dot" title="Concept"></span>' if concept else ""
        btns.append(f'<button type="button" role="tab" id="{prefix}-t-{key}" aria-controls="{prefix}-p-{key}" aria-selected="{sel}" tabindex="{0 if i == 0 else -1}" data-tab="{key}">{label}{c}</button>')
    return '<div class="dm-tabs" role="tablist">' + "".join(btns) + "</div>"

def _panel(prefix, key, body, first=False, concept_note=None):
    hidden = "" if first else " hidden"
    note = f'<p class="dm-note">{CONCEPT} {concept_note}</p>' if concept_note else ""
    return f'<section class="dm-panel" role="tabpanel" id="{prefix}-p-{key}" aria-labelledby="{prefix}-t-{key}" data-panel="{key}"{hidden}>{note}{body}</section>'

def _frame(url, inner, cls=""):
    return (f'<div class="dm-browser {cls}"><div class="dm-bar"><span></span><span></span><span></span>'
            f'<p class="dm-url">{url}</p></div><div class="dm-screen">{inner}</div></div>')

def _phone(inner, cls=""):
    return f'<div class="dm-phone {cls}"><div class="dm-notch"></div><div class="dm-pscreen">{inner}</div></div>'

def _legend(text):
    return f'<p class="dm-legend"><span class="dm-sample">Sample experience</span> {text}</p>'

# ---------------------------------------------------------------- VYBX Live
# Photos: Unsplash License (free commercial use, no attribution required), served from the Unsplash CDN.
# Sources are listed in tools/IMAGE-SOURCES.md. No Festival of Good photography or branding is used.
U = {
    "hero": "photo-1786627234198-c9324e4f67b4", "facepaint": "photo-1764662367028-9d70a9942d95", "facepaint2": "photo-1514793302631-293f95fcd7e7",
    "coffee": "photo-1495474472287-4d71bcdd2085", "wood": "photo-1766933330352-81ff095ad04a", "books": "photo-1774070231417-4bf4d2025878",
    "farm": "photo-1687199129802-3e4cc27baac0", "textiles": "photo-1780767571176-6e173e76593d",
    "pho": "photo-1582878826629-29b7ad1cdc43", "bbq": "photo-1626323107927-008ae2828ab6", "icecream": "photo-1718810125230-e8e2271354f5",
    "tacos": "photo-1768716575089-7ba787da9afb", "mill": "photo-1696586319891-e6545ba39c2c", "mural": "photo-1769265114376-50b2a7528258",
    "square": "photo-1696699651613-b81a429a0fec", "overlook": "photo-1664762822796-d96e69c7d506",
}

def img(key, w, h, alt="", cls="", eager=False):
    base = f"https://images.unsplash.com/{U[key]}?fit=crop&auto=format&q=60"
    src = f"{base}&w={w}&h={h}"
    srcset = f"{src} 1x, {base}&w={w*2}&h={h*2}&q=45 2x"
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    a = f'alt="{alt}"' if alt else 'alt="" aria-hidden="true"'
    return f'<img class="{cls}" src="{src}" srcset="{srcset}" width="{w}" height="{h}" {a} {load} decoding="async">'

def live_demo(pid="lv", phones=True):
    tabs = [("welcome", "Welcome", False), ("schedule", "Schedule", False), ("vendors", "Vendors", False),
            ("food", "Food", False), ("attractions", "Attractions", True), ("map", "Map", False), ("passport", "Passport", True)]
    welcome = f"""
<div class="dm-photohero">
{img("hero", 1000, 400, "Families and colorful market stalls on a festival street", "dm-ph-bg", eager=True)}
<div class="dm-ph-shade"></div>
<div class="dm-ph-copy">
<p class="dm-ph-badge">Free · All ages</p>
<h4>Main Street<br>Community Festival</h4>
<p class="dm-ph-meta">Sat, May 16 · 11 AM–6 PM<br>Main Street &amp; Town Green</p>
</div>
<div class="dm-ph-insets">{img("facepaint", 150, 110, "Child with butterfly face paint", "dm-inset", eager=True)}{img("tacos", 150, 110, "Tacos from a festival food vendor", "dm-inset", eager=True)}</div>
<div class="dm-ph-bunting" aria-hidden="true"></div>
</div>
<div class="dm-row3">
<div class="dm-card dm-now"><p class="dm-k">Happening now</p><b>Town Green Stage · Blue Ridge Trio</b><span>Until 1:30 PM</span></div>
<div class="dm-card"><p class="dm-k">Update from organizers</p><b>Kids' face painting moved to Zone C</b><span>12 min ago</span></div>
<div class="dm-card"><p class="dm-k">You're checked in</p><b>Party of 4 · Welcome, Maya!</b><span>Thanks for coming</span></div>
</div>
<div class="dm-row4"><button type="button" class="dm-tile" data-goto="schedule">Schedule</button><button type="button" class="dm-tile" data-goto="vendors">Vendors</button><button type="button" class="dm-tile" data-goto="food">Food</button><button type="button" class="dm-tile" data-goto="map">Map</button></div>"""
    sched_rows = [("11:00 AM", "Opening welcome", "Town Green Stage", "Main stage", "main"), ("11:30 AM", "Pottery demo", "Makers Tent", "Hands-on", "hands"),
                  ("12:30 PM", "Blue Ridge Trio", "Town Green Stage", "Live music", "music"), ("1:00 PM", "Kids' face painting & crafts", "Zone C", "Family", "family"),
                  ("2:00 PM", "Chef cook-off", "Food Court", "Food", "food"), ("6:00 PM", "Lantern walk", "Main Street", "Evening", "evening")]
    schedule = '<div class="dm-chips"><span class="on">All</span><span>Live music</span><span>Family</span><span>Food</span></div><ul class="dm-list dm-sched">' + "".join(
        f'<li class="k-{k}{" is-now" if n == "Blue Ridge Trio" else ""}"><time>{t}</time><div><b>{n}</b><span>{p}</span></div><em>{"Now" if n == "Blue Ridge Trio" else c}</em></li>' for t, n, p, c, k in sched_rows) + "</ul>"
    vend = [("The Daily Grind Coffee Co.", "Coffee & tea", "B12", "coffee"), ("Martínez Woodworks", "Handmade goods", "A04", "wood"),
            ("Main St. Books", "Books", "A09", "books"), ("Riverside Arts", "Kids' face painting", "C02", "facepaint2"),
            ("Green Acre Farm", "Local produce", "D07", "farm"), ("Little Loom Studio", "Arts &amp; crafts", "A15", "textiles")]
    vendors = '<div class="dm-search">Search vendors, booths or categories</div><div class="dm-vgrid">' + "".join(
        f'<div class="dm-vcard">{img(k2, 240, 120)}<div class="dm-vbody"><div><b>{n}</b><span>{k} · Booth {b}</span></div><button type="button" class="dm-save" aria-label="Save {n}">Save</button></div></div>'
        for n, k, b, k2 in vend) + "</div>"
    foods = [("Pho Main Street", "Vietnamese · Booth F03", "Vegetarian options", "pho"), ("Smoke &amp; Oak BBQ", "Barbecue · Booth F05", "Gluten-free sides", "bbq"),
             ("Sweet Spoon Creamery", "Ice cream · Booth F08", "Dairy-free sorbet", "icecream"), ("Taco Norte", "Mexican · Booth F11", "Vegan tacos", "tacos")]
    food = '<div class="dm-chips"><span class="on">All food</span><span>Vegetarian</span><span>Dessert</span></div><ul class="dm-list dm-food">' + "".join(
        f'<li>{img(k, 72, 56, cls="dm-thumb")}<div><b>{n}</b><span>{d}</span></div><em>{t}</em></li>' for n, d, t, k in foods) + "</ul>"
    attr = [("Historic Mill &amp; Museum", "Landmark · 6 min walk", "Open until 5 PM", "mill"), ("Main Street Art Trail", "Outdoor art · 3 min walk", "12 murals", "mural"),
            ("Old Town Square", "Shops &amp; cafés · 9 min walk", "Festival discounts", "square"), ("Heron Point Overlook", "Scenic river view · 12 min walk", "Best at sunset", "overlook")]
    attractions = '<div class="dm-agrid">' + "".join(
        f'<div class="dm-acard">{img(k, 240, 130)}<div class="dm-vbody"><div><b>{n}</b><span>{d}</span></div><em>{t}</em></div></div>' for n, d, t, k in attr) + "</div>"
    mapsvg = """<svg class="dm-map" viewBox="0 0 520 260" role="img" aria-label="Sample Main Street Community Festival map with stage, vendor rows, food court and family zone">
<rect x="0" y="0" width="520" height="260" rx="14" fill="#eef1f5"/>
<path d="M0 214 C120 190 220 240 330 212 S470 190 520 205 V260 H0Z" fill="#cfe3f5"/>
<rect x="24" y="24" width="120" height="70" rx="10" fill="#e9ddff"/><text x="84" y="64" text-anchor="middle">Town Green Stage</text>
<rect x="170" y="24" width="150" height="34" rx="8" fill="#fde7f3"/><text x="245" y="46" text-anchor="middle">Vendors · Row A</text>
<rect x="170" y="70" width="150" height="34" rx="8" fill="#fde7f3"/><text x="245" y="92" text-anchor="middle">Vendors · Row B</text>
<rect x="346" y="24" width="150" height="80" rx="10" fill="#fff1d6"/><text x="421" y="68" text-anchor="middle">Food Court</text>
<rect x="24" y="118" width="140" height="64" rx="10" fill="#dcfce7"/><text x="94" y="155" text-anchor="middle">Zone C · Family</text>
<rect x="190" y="124" width="110" height="52" rx="10" fill="#e0e7ff"/><text x="245" y="155" text-anchor="middle">Help &amp; First Aid</text>
<circle cx="245" cy="47" r="7" fill="#6d3fd1"/><circle cx="421" cy="56" r="7" fill="#d9468f"/>
</svg><p class="dm-cap">Tap a zone to see who's there. Your saved booths are highlighted.</p>"""
    passport = """<div class="dm-pass"><div class="dm-pts"><b>120</b><span>of 200 points</span><div class="dm-meter"><i style="width:60%"></i></div><p>80 points to a free festival poster</p></div>
<div class="dm-stamps"><span class="got">Coffee</span><span class="got">Books</span><span class="got">Art Trail</span><span>Mill</span><span>Farm</span><span>Square</span></div></div>"""
    panels = (_panel(pid, "welcome", welcome, True) + _panel(pid, "schedule", schedule) + _panel(pid, "vendors", vendors) +
              _panel(pid, "food", food) + _panel(pid, "attractions", attractions, concept_note="Destination guides to restaurants, attractions and landmarks are planned.") +
              _panel(pid, "map", mapsvg) + _panel(pid, "passport", passport, concept_note="Digital passports with points and rewards are planned."))
    inner = '<div class="dm-app dm-live"><div class="dm-ebar"><span class="dm-elogo">MSF</span><b>Main Street Community Festival</b><span class="dm-pill dm-pill-sample">Sample Festival</span></div>' + _tabs(pid, tabs) + f'<div class="dm-panels">{panels}</div></div>'
    desk = _frame("mainstreetfestival · {{PLAIN_VYBX}} Live", inner)
    ph = ""
    if phones:
        biz = """<div class="dm-ptop">Main Street Community Festival</div>""" + img("coffee", 190, 96, "Coffee drinks from The Daily Grind Coffee Co.", "dm-cover") + """<div class="dm-biz"><h5>The Daily Grind Coffee Co.</h5><p>Coffee &amp; tea · Booth B12</p>
<p class="dm-about">Small-batch coffee roasted on Main Street. Try the festival cold brew.</p>
<div class="dm-actions"><span class="dm-b">Save</span><span class="dm-b ghost">Find on map</span></div>
<div class="dm-stampbox"><span class="dm-concept">Concept</span> Passport stamp here: +20 points</div></div>"""
        vp = """<div class="dm-ptop">My Passport <span class="dm-concept">Concept</span></div><div class="dm-pass sm"><div class="dm-pts"><b>120</b><span>points</span><div class="dm-meter"><i style="width:60%"></i></div><p>Next reward at 200</p></div>
<div class="dm-stamps"><span class="got">Coffee</span><span class="got">Books</span><span class="got">Art Trail</span><span>Mill</span><span>Farm</span><span>Square</span></div></div>"""
        ph = f'<div class="dm-phones">{_phone(biz, "p1")}{_phone(vp, "p2")}</div>'
    legend = _legend('Fictional festival. Tap the tabs to explore. Items marked <span class="dm-concept">Concept</span> are planned, not yet available.')
    return f'<div class="dm dm-stage-live" data-demo>{desk}{ph}</div>{legend}'

# ---------------------------------------------------------------- VYBX Engage
def engage_demo(pid="en"):
    tabs = [("directory", "Member directory", False), ("profile", "Member profile", False), ("referrals", "Referrals", False), ("messages", "Messages", True)]
    members = [("Daniel Okafor", "The Daily Grind Coffee Co.", "Food & beverage", "#6d3fd1"), ("Priya Shah", "Riverside Arts", "Nonprofit", "#d9468f"),
               ("Luis Martínez", "Martínez Woodworks", "Manufacturing", "#2f6aa0"), ("Grace Thompson", "Main St. Books", "Retail", "#147a4a"),
               ("Kevin Nguyen", "Nguyen CPA Group", "Finance", "#b45309"), ("Aisha Bello", "Bello Realty", "Real estate", "#7c3aed")]
    directory = '<div class="dm-search">Search members by name, business or industry</div><div class="dm-chips"><span class="on">All industries</span><span>Food &amp; beverage</span><span>Finance</span><span>Nonprofit</span></div><div class="dm-grid">' + "".join(
        f'<div class="dm-vendor"><span class="dm-av" style="background:{c}">{n[0]}</span><div><b>{n}</b><span>{b} · {i}</span></div></div>' for n, b, i, c in members) + "</div>"
    profile = """<div class="dm-prof"><span class="dm-av lg" style="background:#b45309">K</span><div><h5>Kevin Nguyen</h5><p>Owner · Nguyen CPA Group</p><p class="dm-tags"><span>Finance</span><span>Small business tax</span><span>Member since 2021</span></p></div></div>
<p class="dm-about">Helps local owners with bookkeeping, payroll and tax planning. Looking to meet commercial lenders and HR consultants.</p>
<div class="dm-actions"><span class="dm-b">Send a referral</span><span class="dm-b ghost">Visit website</span></div>"""
    refs = [("Aisha Bello → Kevin Nguyen", "Bookkeeping for a new property client", "Sent"), ("Kevin Nguyen → Luis Martínez", "Custom shelving for a client office", "Closed: won"),
            ("Priya Shah → Daniel Okafor", "Coffee for the spring gala", "In progress")]
    referrals = '<div class="dm-row3"><div class="dm-card"><p class="dm-k">Referrals this quarter</p><b class="dm-big">42</b></div><div class="dm-card"><p class="dm-k">Closed business</p><b class="dm-big">17</b></div><div class="dm-card"><p class="dm-k">Members active</p><b class="dm-big">86%</b></div></div><ul class="dm-list">' + "".join(
        f'<li><div><b>{a}</b><span>{d}</span></div><em>{s}</em></li>' for a, d, s in refs) + "</ul>"
    messages = '<ul class="dm-list"><li><div><b>Grace Thompson</b><span>Loved your talk at the breakfast. Coffee next week?</span></div><em>2h</em></li><li><div><b>Chamber staff</b><span>Reminder: Business After Hours is Thursday at 5:30.</span></div><em>1d</em></li></ul>'
    panels = (_panel(pid, "directory", directory, True) + _panel(pid, "profile", profile) + _panel(pid, "referrals", referrals) +
              _panel(pid, "messages", messages, concept_note="In-app member messaging is planned."))
    inner = '<div class="dm-app"><div class="dm-ebar"><span class="dm-elogo">RBA</span><b>Riverside Business Association</b><span class="dm-pill">Members</span></div>' + _tabs(pid, tabs) + f'<div class="dm-panels">{panels}</div></div>'
    legend = _legend('Fictional association and members. Numbers are illustrative. <span class="dm-concept">Concept</span> items are planned.')
    return f'<div class="dm" data-demo>{_frame("members.riversidebusiness · {{PLAIN_VYBX}} Engage", inner)}</div>{legend}'

# ---------------------------------------------------------------- VYBX Connect
def connect_demo(pid="cn"):
    cats = [("housing", "Housing help"), ("food", "Food"), ("clothing", "Clothing"), ("family", "Family services"), ("health", "Health & support"), ("safety", "Safety & support")]
    tabs = [(k, l, False) for k, l in cats]
    data = {
        "housing": [("Riverside Housing Partners", "Rental and utility assistance", "Mon–Fri 9–5 · Walk-ins Tue"), ("Hope Street Shelter", "Emergency shelter", "Open 24 hours")],
        "food": [("Riverside Community Pantry", "Groceries, no ID needed", "Wed 3–7 · Sat 9–12"), ("St. Luke's Hot Meals", "Free dinner", "Daily 5–6:30 PM")],
        "clothing": [("Second Look Closet", "Clothing and shoes for all ages", "Thu 10–4"), ("Coats for Kids", "Winter coats, sizes 2–16", "Nov–Feb, Sat 10–2")],
        "family": [("Little Steps Family Center", "Parenting support and child care referrals", "Mon–Thu 9–6"), ("Riverside Library Help Desk", "Forms, job search and digital help", "Daily 10–8")],
        "health": [("Riverside Free Clinic", "Primary care, sliding scale", "Tue & Thu evenings"), ("Neighbor Recovery Line", "Peer support, call or text", "Every day 8 AM–10 PM")],
        "safety": [("Safe Harbor Helpline", "Confidential support, call or text", "24 hours a day"), ("Legal Aid Partners", "Protective orders and legal advice", "Mon–Fri 9–5")],
    }
    panels = ""
    for i, (k, label) in enumerate(cats):
        rows = "".join(f'<li><div><b>{n}</b><span>{d}</span><span class="dm-hours">{h}</span></div><span class="dm-b sm">Call</span></li>' for n, d, h in data[k])
        extra = ""
        if k == "safety":
            extra = '<div class="dm-safe"><span class="dm-exit">Quick exit</span><p>No account, no sign-in, and nothing saved about your visit. Use Quick exit to leave this page instantly.</p></div>'
        panels += _panel(pid, k, extra + f'<ul class="dm-list dm-res">{rows}</ul>', i == 0)
    inner = ('<div class="dm-app dm-connect"><div class="dm-ebar"><span class="dm-elogo">RC</span><b>Riverside Community Resource Guide</b><span class="dm-pill">No sign-in needed</span></div>'
             '<div class="dm-search">What do you need help with?</div>' + _tabs(pid, tabs) + f'<div class="dm-panels">{panels}</div></div>')
    legend = _legend('<span class="dm-concept">Concept</span> Year-round resource guide with fictional organizations. The "Find help today" resource spotlight inside VYBX Live events is available today.')
    return f'<div class="dm" data-demo>{_frame("help.riverside · {{PLAIN_VYBX}} Connect", inner)}</div>{legend}'

DEMO_JS = """<script>(function(){document.querySelectorAll('[data-demo]').forEach(function(d){
var tabs=[].slice.call(d.querySelectorAll('[role=tab]'));
function sel(t){tabs.forEach(function(x){var on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;var p=d.querySelector('#'+x.getAttribute('aria-controls'));if(p)p.hidden=!on;});}
tabs.forEach(function(t,i){t.addEventListener('click',function(){sel(t);});t.addEventListener('keydown',function(e){var n=null;if(e.key==='ArrowRight')n=tabs[(i+1)%tabs.length];if(e.key==='ArrowLeft')n=tabs[(i-1+tabs.length)%tabs.length];if(n){e.preventDefault();sel(n);n.focus();}});});
d.querySelectorAll('[data-goto]').forEach(function(b){b.addEventListener('click',function(){var t=d.querySelector('[role=tab][data-tab="'+b.getAttribute('data-goto')+'"]');if(t){sel(t);t.focus();}});});
d.querySelectorAll('.dm-save').forEach(function(b){b.addEventListener('click',function(){var s=b.classList.toggle('on');b.textContent=s?'Saved':'Save';});});
});})();</script>"""
