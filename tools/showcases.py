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
# Photos: Unsplash License (free commercial use, no attribution required), hosted locally in assets/showcase/photos/.
# Sources are listed in tools/IMAGE-SOURCES.md. No Festival of Good photography or branding is used.
# Local copies (assets/showcase/photos/), sized for their slots. Keys -> file names.
PHOTO = "/assets/showcase/photos/"
SIZES = {"hero": (1100, 440), "balloons": (240, 176), "tacos": (240, 176), "coffee": (360, 180), "wood": (360, 180),
         "books": (360, 180), "palette": (360, 180), "farm": (360, 180), "textiles": (360, 180), "pho": (128, 100),
         "bbq": (128, 100), "icecream": (128, 100), "mill": (360, 195), "mural": (360, 195), "square": (360, 195), "overlook": (360, 195)}

def img(key, w, h, alt="", cls="", eager=False):
    fw, fh = SIZES[key]
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    a = f'alt="{alt}"' if alt else 'alt="" aria-hidden="true"'
    return f'<img class="{cls}" src="{PHOTO}{key}.webp" width="{fw}" height="{fh}" {a} {load} decoding="async">'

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
<div class="dm-ph-insets">{img("balloons", 150, 110, "Bunch of colorful festival balloons", "dm-inset", eager=True)}{img("tacos", 150, 110, "Tacos from a festival food vendor", "dm-inset", eager=True)}</div>
<div class="dm-ph-bunting" aria-hidden="true"></div>
</div>
<div class="dm-row3">
<div class="dm-card dm-now"><p class="dm-k">Happening now</p><b>Town Green Stage · Blue Ridge Trio</b><span>Until 1:30 PM</span></div>
<div class="dm-card"><p class="dm-k">Update from organizers</p><b>Kids' craft tent moved to Zone C</b><span>12 min ago</span></div>
<div class="dm-card"><p class="dm-k">You're checked in</p><b>Party of 4 · Welcome, Maya!</b><span>Thanks for coming</span></div>
</div>
<div class="dm-row4"><button type="button" class="dm-tile" data-goto="schedule">Schedule</button><button type="button" class="dm-tile" data-goto="vendors">Vendors</button><button type="button" class="dm-tile" data-goto="food">Food</button><button type="button" class="dm-tile" data-goto="map">Map</button></div>"""
    sched_rows = [("11:00 AM", "Opening welcome", "Town Green Stage", "Main stage", "main"), ("11:30 AM", "Pottery demo", "Makers Tent", "Hands-on", "hands"),
                  ("12:30 PM", "Blue Ridge Trio", "Town Green Stage", "Live music", "music"), ("1:00 PM", "Kids' painting & crafts", "Zone C", "Family", "family"),
                  ("2:00 PM", "Chef cook-off", "Food Court", "Food", "food"), ("6:00 PM", "Lantern walk", "Main Street", "Evening", "evening")]
    schedule = '<div class="dm-chips"><span class="on">All</span><span>Live music</span><span>Family</span><span>Food</span></div><ul class="dm-list dm-sched">' + "".join(
        f'<li class="k-{k}{" is-now" if n == "Blue Ridge Trio" else ""}"><time>{t}</time><div><b>{n}</b><span>{p}</span></div><em>{"Now" if n == "Blue Ridge Trio" else c}</em></li>' for t, n, p, c, k in sched_rows) + "</ul>"
    vend = [("The Daily Grind Coffee Co.", "Coffee & tea", "B12", "coffee"), ("Martínez Woodworks", "Handmade goods", "A04", "wood"),
            ("Main St. Books", "Books", "A09", "books"), ("Riverside Arts", "Kids' painting &amp; crafts", "C02", "palette"),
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
# Mirrors what the production LeadShare apps do for members today: meeting and guest check-in,
# who's here, member directory and profiles (looking for / sends referrals to / introductions),
# industry seats, announcements and meetings, plus staff attendance. Messaging is Concept.
# Photos: Unsplash License, local copies in assets/engage/ (no recognizable faces).
EPH = "/assets/engage/"
MEMBERS = [
    ("ms", "Maria Santos", "Owner", "Riverside Bakehouse", "Food &amp; beverage", "bakery", "Bakery &amp; catering",
     "Fresh breads, pastries and breakfast catering for offices and events.", "Office managers and event planners who order breakfast regularly",
     ["Event venues", "Florists", "Wedding planners"], ["Property managers", "HR directors"], "(555) 010-2201", "riversidebakehouse.example"),
    ("kn", "Kevin Nguyen", "Owner", "Nguyen CPA Group", "Finance", "cpa", "Accounting &amp; tax",
     "Bookkeeping, payroll and tax planning for small businesses and their owners.", "Business owners with 5–50 employees",
     ["Commercial lenders", "Attorneys", "Insurance agents"], ["Commercial lenders", "HR consultants"], "(555) 010-2202", "nguyencpa.example"),
    ("ab", "Aisha Bello", "Broker", "Bello Realty", "Real estate", "realty", "Residential real estate",
     "Helps families buy and sell homes across Riverside and nearby towns.", "Families relocating to the area and first-time buyers",
     ["Mortgage lenders", "Home inspectors", "Movers"], ["Relocation managers", "Builders"], "(555) 010-2203", "bellorealty.example"),
    ("tb", "Tom Becker", "Owner", "Becker Print &amp; Sign", "Marketing &amp; print", "print", "Print &amp; signage",
     "Business cards, banners, vehicle graphics and event signage.", "Businesses opening a new location or planning an event",
     ["Graphic designers", "Event planners"], ["Marketing directors", "Restaurant owners"], "(555) 010-2204", "beckerprint.example"),
    ("lm", "Luis Martínez", "Owner", "Greenway Landscaping", "Home services", "landscape", "Landscaping",
     "Landscape design, seasonal cleanups and commercial grounds care.", "Property managers and HOA boards",
     ["Pool services", "Roofers", "Realtors"], ["Property managers", "HOA boards"], "(555) 010-2205", "greenwaylandscaping.example"),
    ("ps", "Priya Shah", "Founder", "Stillwater Yoga", "Health &amp; wellness", "yoga", "Fitness &amp; wellness",
     "Yoga classes and on-site workplace wellness sessions.", "Employers looking for team wellness programs",
     ["Chiropractors", "Nutritionists"], ["HR directors", "Office managers"], "(555) 010-2206", "stillwateryoga.example"),
    ("gt", "Grace Thompson", "Owner", "Main Street Flower Shop", "Retail", "florist", "Florist",
     "Flowers for weddings, events, sympathy and corporate accounts.", "Event venues and businesses with weekly arrangements",
     ["Bakeries", "Photographers", "Event venues"], ["Wedding planners", "Funeral homes"], "(555) 010-2207", "mainstreetflowers.example"),
    ("sp", "Sam Patel", "Owner", "Patel IT Solutions", "Technology", "tech", "IT support",
     "Managed IT, cybersecurity and Wi-Fi setup for small offices.", "Offices with 10–40 computers and no IT staff",
     ["Accountants", "Office furniture dealers"], ["Practice managers", "Office managers"], "(555) 010-2208", "patelit.example"),
]
HERE = ["ms", "kn", "ab", "tb", "ps", "sp"]
CATS = ["Food &amp; beverage", "Finance", "Real estate", "Home services", "Health &amp; wellness", "Technology"]

def _eimg(name, w, h, cls="", alt=""):
    a = f'alt="{alt}"' if alt else 'alt="" aria-hidden="true"'
    return f'<img class="{cls}" src="{EPH}{name}.webp" width="{w}" height="{h}" {a} loading="lazy" decoding="async">'

def _initials(n): return "".join(p[0] for p in n.split()[:2])

def _profile_html(m):
    mid, name, role, biz, cat, photo, seat, does, looking, refs, intro, phone, web = m
    chips = lambda xs: "".join(f"<span>{x}</span>" for x in xs)
    return (f'<div class="eg-prof">{_eimg(photo, 320, 180, "eg-cover")}'
            f'<div class="eg-pbody"><span class="eg-ini">{_initials(name)}</span><h5>{name}</h5><p class="eg-sub">{role} · {biz}</p>'
            f'<p class="eg-tags"><span class="eg-seat">Industry seat: {seat}</span><span>{cat}</span></p>'
            f'<p class="eg-does">{does}</p>'
            f'<div class="eg-field"><b>Looking for</b><p>{looking}</p></div>'
            f'<div class="eg-field"><b>Sends referrals to</b><p class="eg-chips">{chips(refs)}</p></div>'
            f'<div class="eg-field"><b>Looking for introductions to</b><p class="eg-chips">{chips(intro)}</p></div>'
            f'<div class="eg-contact"><button type="button" data-demo-msg="Demo only: this would call {phone} from your phone.">Call</button>'
            f'<button type="button" data-demo-msg="Demo only: this would open {web} in a new tab.">Website</button>'
            f'<button type="button" data-demo-msg="Demo only: this would open their LinkedIn profile.">LinkedIn</button></div></div></div>')

def engage_demo(pid="en"):
    tabs = [("checkin", "Check in", False), ("here", "Who's here", False), ("directory", "Directory", False), ("seats", "Industry seats", False),
            ("news", "News &amp; meetings", False), ("staff", "Staff", False), ("messages", "Messages", True)]
    byid = {m[0]: m for m in MEMBERS}
    checkin = f"""<div class="eg-banner">{_eimg("banner", 900, 300, "eg-bimg", "Coffee and pastries on a networking breakfast table")}<div class="eg-bshade"></div>
<div class="eg-bcopy"><p class="eg-bk">Breakfast Lead Share · Tuesday 7:30 AM</p><h4>Riverside Business Network</h4><p>Main Street Café, back room</p></div></div>
<div class="eg-screen"><div class="eg-qr" aria-hidden="true"></div><div><p class="dm-k">Room screen</p><b>Scan to check in</b><p>Members tap their name. Visitors check in as a guest so the host can follow up.</p>
<p class="eg-count"><b data-here-count>{len(HERE)}</b> checked in so far</p></div></div>"""
    here_rows = "".join(f'<li data-open="{i}"><span class="eg-ini sm">{_initials(byid[i][1])}</span><div><b>{byid[i][1]}</b><span>{byid[i][3]} · {byid[i][6]}</span></div><em>Member</em></li>' for i in HERE)
    here = (f'<p class="dm-cap" style="margin:0 0 10px">Tuesday Breakfast Lead Share · tap anyone to see their profile</p><ul class="dm-list eg-here" data-here-list>{here_rows}'
            '<li><span class="eg-ini sm g">JR</span><div><b>Jamie Rivera</b><span>Visiting · Rivera Insurance</span></div><em class="g">Guest</em></li></ul>')
    cards = "".join(
        f'<button type="button" class="eg-card" data-open="{m[0]}" data-cat="{m[4]}" data-search="{(m[1]+" "+m[3]+" "+m[4]+" "+m[6]+" "+m[8]).lower()}">{_eimg(m[5], 320, 180)}<span class="eg-cbody"><b>{m[1]}</b><span>{m[3]}</span><em>{m[4]}</em></span></button>'
        for m in MEMBERS)
    chips = '<button type="button" class="on" data-cat="">All</button>' + "".join(f'<button type="button" data-cat="{c}">{c}</button>' for c in CATS)
    directory = (f'<div data-dir-list><input class="dm-search eg-search" type="search" placeholder="Search members, businesses or what they\'re looking for" aria-label="Search members">'
                 f'<div class="dm-chips eg-filters">{chips}</div><div class="eg-grid">{cards}</div><p class="eg-empty" hidden>No members match. Try another search.</p></div>'
                 f'<div class="eg-detail" data-dir-detail hidden><button type="button" class="eg-back" data-back>← Back to directory</button><div data-detail-body></div></div>')
    seats_rows = "".join(f'<li><div><b>{m[6]}</b><span>{m[3]}</span></div><em>Filled</em></li>' for m in MEMBERS[:6])
    seats = ('<p class="dm-cap" style="margin:0 0 10px">One member per industry keeps referrals flowing to the right person.</p>'
             f'<ul class="dm-list eg-seats">{seats_rows}<li><div><b>Insurance</b><span>Open seat</span></div><em class="open">Open</em></li><li><div><b>Photography</b><span>Open seat</span></div><em class="open">Open</em></li></ul>')
    news = ('<ul class="dm-list"><li><div><b>Welcome our newest member</b><span>Grace Thompson of Main Street Flower Shop joined this month.</span></div><em>Today</em></li>'
            '<li><div><b>Business After Hours moves to the Town Green</b><span>Thursday, 5:30 PM. Bring a guest who could use an introduction.</span></div><em>2 days ago</em></li>'
            '<li><div><b>Update your profile</b><span>Add who you\'re looking to meet so members know who to send your way.</span></div><em>Last week</em></li></ul>')
    meetings = ('<ul class="dm-list"><li><time>Tue 7:30</time><div><b>Breakfast Lead Share</b><span>Main Street Café</span></div><em>Weekly</em></li>'
                '<li><time>Thu 12:00</time><div><b>Lunch &amp; Learn: Getting found online</b><span>Riverside Library, Room B</span></div><em>This week</em></li>'
                '<li><time>Thu 5:30</time><div><b>Business After Hours</b><span>Town Green pavilion</span></div><em>Social</em></li></ul>')
    staff_rows = "".join(f'<li><div><b>{byid[i][1]}</b><span>{byid[i][3]}</span></div><em>Present</em></li>' for i in HERE[:4])
    staff = ('<p class="dm-note" style="background:#eef2ff;color:#3730a3">Staff and group leaders see attendance and member details in their own dashboard.</p>'
             '<div class="dm-row3"><div class="dm-card"><p class="dm-k">Today</p><b>Breakfast Lead Share</b><span>Sample meeting</span></div>'
             '<div class="dm-card"><p class="dm-k">Checked in</p><b data-here-count2>6 members · 1 guest</b><span>Live attendance</span></div>'
             '<div class="dm-card"><p class="dm-k">Follow-up</p><b>1 guest to contact</b><span>Jamie Rivera</span></div></div>'
             f'<ul class="dm-list" style="margin-top:10px">{staff_rows}</ul>')
    messages = '<ul class="dm-list"><li><div><b>Kevin Nguyen</b><span>Great meeting you this morning. Coffee next week?</span></div><em>2h</em></li></ul>'
    panels = (_panel(pid, "checkin", checkin, True) + _panel(pid, "here", here) + _panel(pid, "directory", directory) + _panel(pid, "seats", seats) +
              _panel(pid, "news", '<p class="dm-k" style="margin:0 0 8px">Announcements</p>' + news + '<p class="dm-k" style="margin:16px 0 8px">Upcoming meetings</p>' + meetings) + _panel(pid, "staff", staff) +
              _panel(pid, "messages", messages, concept_note="Member-to-member messaging and referral tracking are planned, not yet available."))
    inner = ('<div class="dm-app"><div class="dm-ebar"><span class="dm-elogo eg-logo">RBN</span><b>Riverside Business Network</b><span class="dm-pill dm-pill-sample">Sample Group</span></div>'
             + _tabs(pid, tabs) + f'<div class="dm-panels">{panels}</div><p class="eg-toast" role="status" aria-live="polite" hidden></p></div>')
    desk = _frame("riversidebusiness · {{PLAIN_VYBX}} Engage", inner)
    p1 = f"""<div class="dm-ptop">Riverside Business Network</div>
<div class="eg-pcheck" data-ci>
{_eimg("badges", 360, 220, "dm-cover")}
<div class="eg-pci"><p class="dm-k">Breakfast Lead Share</p><b>Tuesday · 7:30 AM</b><span>Main Street Café</span>
<div class="eg-ci-form" data-ci-form><p>Tap your name to check in</p><button type="button" class="eg-name" data-ci-me>Jordan Lee · Lee Law Group</button>
<button type="button" class="eg-guest" data-ci-guest>Visiting today? Check in as a guest</button></div>
<div class="eg-ci-done" data-ci-done hidden><span class="eg-tick" aria-hidden="true">✓</span><b data-ci-msg>You're checked in, Jordan!</b><button type="button" class="dm-b" data-goto="here">See who's here</button><button type="button" class="eg-reset" data-ci-reset>Reset demo</button></div>
</div></div>"""
    p2 = f'<div class="dm-ptop">Member profile</div><div class="eg-pprof" data-phone-profile>{_profile_html(byid["kn"])}</div>'
    phones = f'<div class="dm-phones eg-phones">{_phone(p1, "p1")}{_phone(p2, "p2")}</div>'
    tpl = "".join(f'<template data-profile="{m[0]}">{_profile_html(m)}</template>' for m in MEMBERS)
    legend = _legend('Fictional networking group, members and businesses. Try checking in, searching the directory and opening a profile. <span class="dm-concept">Concept</span> items are planned.')
    return f'<div class="dm dm-stage-eng" data-demo data-engage>{desk}{phones}{tpl}</div>{legend}'

ENGAGE_JS = """<script>(function(){document.querySelectorAll('[data-engage]').forEach(function(d){
var toast=d.querySelector('.eg-toast'),tt;
function say(m){if(!toast)return;toast.textContent=m;toast.hidden=false;clearTimeout(tt);tt=setTimeout(function(){toast.hidden=true;},3200);}
d.addEventListener('click',function(e){var b=e.target.closest('[data-demo-msg]');if(b&&d.contains(b)){e.preventDefault();say(b.getAttribute('data-demo-msg'));}});
function tpl(id){var t=d.querySelector('template[data-profile="'+id+'"]');return t?t.innerHTML:'';}
var list=d.querySelector('[data-dir-list]'),det=d.querySelector('[data-dir-detail]'),body=d.querySelector('[data-detail-body]'),phone=d.querySelector('[data-phone-profile]');
function selectTab(key){var t=d.querySelector('[role=tab][data-tab="'+key+'"]');if(t)t.click();}
function open(id){if(!id)return;body.innerHTML=tpl(id);list.hidden=true;det.hidden=false;if(phone)phone.innerHTML=tpl(id);selectTab('directory');}
d.addEventListener('click',function(e){var o=e.target.closest('[data-open]');if(o&&d.contains(o)&&!o.closest('template')){open(o.getAttribute('data-open'));}});
var back=d.querySelector('[data-back]');if(back)back.addEventListener('click',function(){det.hidden=true;list.hidden=false;});
var q=d.querySelector('.eg-search'),cat='',chips=d.querySelectorAll('.eg-filters button'),empty=d.querySelector('.eg-empty');
function filt(){var s=(q.value||'').toLowerCase().trim(),n=0;d.querySelectorAll('.eg-card').forEach(function(c){var ok=(!cat||c.getAttribute('data-cat')===cat)&&(!s||c.getAttribute('data-search').indexOf(s)>-1);c.hidden=!ok;if(ok)n++;});empty.hidden=n>0;}
if(q)q.addEventListener('input',filt);
chips.forEach(function(c){c.addEventListener('click',function(){chips.forEach(function(x){x.classList.toggle('on',x===c);});cat=c.getAttribute('data-cat');filt();});});
var form=d.querySelector('[data-ci-form]'),done=d.querySelector('[data-ci-done]'),msg=d.querySelector('[data-ci-msg]'),hl=d.querySelector('[data-here-list]'),cnt=d.querySelector('[data-here-count]'),added=null;
function checkin(guest){form.hidden=true;done.hidden=false;msg.textContent=guest?"Welcome! You're checked in as a guest.":"You're checked in, Jordan!";
 if(!added&&hl){added=document.createElement('li');added.className='eg-new';added.innerHTML=guest?'<span class="eg-ini sm g">YG</span><div><b>You (guest)</b><span>Just checked in</span></div><em class="g">Guest</em>':'<span class="eg-ini sm">JL</span><div><b>Jordan Lee</b><span>Lee Law Group · Just checked in</span></div><em>Member</em>';hl.insertBefore(added,hl.firstChild);if(cnt)cnt.textContent=String(Number(cnt.textContent)+1);}}
var me=d.querySelector('[data-ci-me]'),gu=d.querySelector('[data-ci-guest]'),rs=d.querySelector('[data-ci-reset]');
if(me)me.addEventListener('click',function(){checkin(false);});if(gu)gu.addEventListener('click',function(){checkin(true);});
if(rs)rs.addEventListener('click',function(){form.hidden=false;done.hidden=true;if(added){added.remove();added=null;if(cnt)cnt.textContent=String(Number(cnt.textContent)-1);}});
});})();</script>"""


# ---------------------------------------------------------------- VYBX Connect
# Accuracy: inside VYBX Live events today = "Find help today" spotlight, organization profiles with
# categories/search, saved resources kept in the visitor's browser for that event (no account). The year-round guide,
# Quick exit and "Before you go" eligibility details are Concept. Photos: Unsplash License, assets/connect/.
CPH = "/assets/connect/"
CCATS = [("food", "Food"), ("housing", "Housing"), ("clothing", "Clothing"), ("family", "Family"),
         ("health", "Health"), ("everyday", "Everyday help"), ("safety", "Safety &amp; support")]
CCAT = dict(CCATS)
ORGS = [
    ("pantry", "Riverside Community Pantry", "food", "/assets/engage/pantry.webp", "Groceries and fresh produce",
     "A neighborhood pantry run by volunteers. Stop by for groceries, fresh produce and household basics.",
     ["Groceries", "Fresh produce", "Baby supplies"], "Wed 3–7 PM · Sat 9 AM–12 PM", "214 Mill Street", "(555) 010-3101", "No ID or proof of income needed. Bring a bag if you can."),
    ("meals", "St. Luke's Community Meals", "food", CPH + "meals.webp", "Free hot dinner, every day",
     "A free, sit-down dinner open to everyone. No sign-up and no questions asked.",
     ["Hot meals", "Take-home plates"], "Daily 5–6:30 PM", "40 Church Street", "(555) 010-3102", "Open to everyone. Just come in."),
    ("housing", "Riverside Housing Partners", "housing", CPH + "housing.webp", "Rental and utility assistance",
     "Helps families stay housed with emergency rent and utility help, and finds housing for those who need it.",
     ["Rent help", "Utility bills", "Housing search"], "Mon–Fri 9 AM–5 PM · Walk-ins Tue", "88 Oak Avenue, Suite 2", "(555) 010-3103", "Bring a lease or a past-due notice if you have one."),
    ("closet", "Second Look Closet", "clothing", CPH + "clothing.webp", "Clothing and shoes for all ages",
     "Free clothing, shoes and coats for children and adults, including outfits for job interviews.",
     ["Clothing", "Winter coats", "Interview outfits"], "Thu 10 AM–4 PM", "12 Station Road", "(555) 010-3104", "Up to two visits a month per household."),
    ("steps", "Little Steps Family Center", "family", CPH + "family.webp", "Parenting support and child care referrals",
     "Playgroups, parenting classes and help finding affordable child care.",
     ["Parenting classes", "Child care referrals", "Playgroups"], "Mon–Thu 9 AM–6 PM", "301 Elm Street", "(555) 010-3105", "Free for families with children under 6."),
    ("clinic", "Riverside Free Clinic", "health", CPH + "clinic.webp", "Primary care on a sliding scale",
     "Checkups, prescriptions and referrals for adults without insurance.",
     ["Checkups", "Prescriptions", "Referrals"], "Tue &amp; Thu 5–8 PM", "17 Hospital Drive", "(555) 010-3106", "Call ahead for an appointment. Walk-ins when space allows."),
    ("library", "Riverside Library Help Desk", "everyday", CPH + "library.webp", "Forms, job search and digital help",
     "Staff help with applications, résumés, printing and getting online.",
     ["Job search", "Applications", "Computer help"], "Daily 10 AM–8 PM", "1 Library Square", "(555) 010-3107", "Library card not required."),
    ("harbor", "Safe Harbor Helpline", "safety", CPH + "helpline.webp", "Confidential support, call or text",
     "Confidential support for anyone affected by domestic violence, any time of day.",
     ["24-hour support", "Safety planning", "Shelter referrals"], "24 hours a day", "Call or text", "(555) 010-3108", "You don't need to give your name."),
    ("legal", "Legal Aid Partners", "safety", CPH + "legal.webp", "Protective orders and legal advice",
     "Free legal advice and help with protective orders, housing and family matters.",
     ["Protective orders", "Tenant rights", "Family law"], "Mon–Fri 9 AM–5 PM", "55 Court Street", "(555) 010-3109", "Free for people who qualify."),
]

def _cimg(src, w, h, cls="", alt=""):
    a = f'alt="{alt}"' if alt else 'alt="" aria-hidden="true"'
    return f'<img class="{cls}" src="{src}" width="{w}" height="{h}" {a} loading="lazy" decoding="async">'

def _org_html(o):
    oid, name, cat, img, short, about, offers, hours, addr, phone, before = o
    chips = "".join(f"<span>{x}</span>" for x in offers)
    where = "" if addr == "Call or text" else f'<button type="button" data-demo-msg="Demo only: this would open directions to {addr}.">Directions</button>'
    return (f'<div class="eg-prof cn-prof">{_cimg(img, 320, 180, "eg-cover")}<div class="eg-pbody cn-pbody">'
            f'<h5>{name}</h5><p class="eg-tags"><span class="cn-cat">{CCAT[cat]}</span></p><p class="eg-does">{about}</p>'
            f'<div class="eg-field"><b>What they offer</b><p class="eg-chips">{chips}</p></div>'
            f'<div class="eg-field"><b>When</b><p>{hours}</p></div><div class="eg-field"><b>Where</b><p>{addr}</p></div>'
            f'<div class="eg-field"><b>Before you go <span class="dm-concept">Concept</span></b><p>{before}</p></div>'
            f'<div class="eg-contact"><button type="button" data-demo-msg="Demo only: this would call {phone} from your phone.">Call</button>{where}'
            f'<button type="button" class="cn-save" data-save="{oid}" aria-pressed="false">Save</button></div>'
            f'<p class="cn-privacy">Sample only: saves here reset when you leave this page.</p></div></div>')

def connect_demo(pid="cn"):
    tabs = [("find", "Find help", False), ("saved", 'Saved <span class="cn-n" data-saved-n>0</span>', False),
            ("safety", "Safety &amp; support", False), ("partners", "Partner updates", True)]
    by = {o[0]: o for o in ORGS}
    tiles = '<button type="button" class="on" data-cat="">All</button>' + "".join(f'<button type="button" data-cat="{k}"><i class="cn-i cn-{k}" aria-hidden="true"></i>{l}</button>' for k, l in CCATS)
    cards = "".join(
        f'<button type="button" class="eg-card" data-open="{o[0]}" data-cat="{o[2]}" data-search="{(o[1]+" "+CCAT[o[2]]+" "+o[4]+" "+" ".join(o[6])).lower()}">{_cimg(o[3], 320, 180)}'
        f'<span class="eg-cbody"><b>{o[1]}</b><span>{o[4]}</span><em>{CCAT[o[2]]}</em><span class="cn-hours">{o[7]}</span></span></button>' for o in ORGS)
    find = (f'<div data-dir-list><div class="eg-banner cn-banner">{_cimg(CPH + "banner.webp", 900, 300, "eg-bimg", "Donated clothing and household items in boxes")}<div class="eg-bshade"></div>'
            '<div class="eg-bcopy"><p class="eg-bk">Riverside Community Resource Guide</p><h4>What do you need help with?</h4><p>Free and low-cost help near you. No sign-in needed.</p></div></div>'
            '<input class="dm-search eg-search cn-search" type="search" placeholder="Search for food, rent help, coats, a clinic…" aria-label="Search resources">'
            f'<div class="dm-chips eg-filters cn-filters">{tiles}</div><div class="eg-grid">{cards}</div><p class="eg-empty" hidden>Nothing matches yet. Try another word, or call 211 for help.</p></div>'
            '<div class="eg-detail" data-dir-detail hidden><button type="button" class="eg-back" data-back>← Back to resources</button><div data-detail-body></div></div>')
    saved = ('<div class="cn-howsave"><p><b>In this sample,</b> saved resources are kept only while this page is open and reset when you leave or reload it.</p>'
             '<p><b>At VYBX Live events today,</b> visitors can save resources without an account. Saves are kept in the browser on their own phone for that event, so they may be lost if browser data is cleared or a different phone or browser is used.</p></div>'
             '<ul class="dm-list" data-saved-list></ul><p class="cn-empty" data-saved-empty>Nothing saved yet. Tap <b>Save</b> on any resource to add it here.</p>')
    srows = "".join(f'<li data-open="{i}"><div><b>{by[i][1]}</b><span>{by[i][4]} · {by[i][7]}</span></div><em>Open</em></li>' for i in ("harbor", "legal"))
    safety = ('<div class="dm-safe cn-safe"><button type="button" class="dm-exit" data-quick-exit>Quick exit</button>'
              '<p><span class="dm-concept">Concept</span> Quick exit leaves this page right away and opens a weather website. Browsing this guide doesn\'t require an account or sign-in.</p></div>'
              f'<ul class="dm-list" style="margin-top:12px">{srows}</ul>')
    partners = ('<ul class="dm-list"><li><div><b>Riverside Community Pantry</b><span>Extra Saturday hours through January</span></div><em>Updated today</em></li>'
                '<li><div><b>Second Look Closet</b><span>Winter coats in all sizes now available</span></div><em>2 days ago</em></li>'
                '<li><div><b>Riverside Housing Partners</b><span>Walk-in hours moved to Tuesday mornings</span></div><em>Last week</em></li></ul>')
    panels = (_panel(pid, "find", find, True) + _panel(pid, "saved", saved) + _panel(pid, "safety", safety) +
              _panel(pid, "partners", partners, concept_note="Partners updating their own hours and services is planned, not yet available."))
    inner = ('<div class="dm-app"><div class="dm-ebar"><span class="dm-elogo cn-logo">RC</span><b>Riverside Community Resource Guide</b>'
             '<span class="dm-pill dm-pill-sample">Sample Guide</span></div>' + _tabs(pid, tabs) +
             f'<div class="dm-panels">{panels}</div><p class="eg-toast" role="status" aria-live="polite" hidden></p></div>')
    desk = _frame("help.riverside · {{PLAIN_VYBX}} Connect", inner)
    spot = "".join(f'<li data-open="{i}"><div><span class="cn-ti">Table {t}</span><b>{by[i][1]}</b><span>{by[i][4]}</span></div></li>'
                   for i, t in (("pantry", 4), ("housing", 7), ("closet", 9), ("clinic", 12)))
    p1 = (f'<div class="dm-ptop">Riverside Community Day</div>{_cimg("/assets/showcase/photos/square.webp", 360, 200, "dm-cover")}'
          '<div class="cn-p1"><span class="cn-avail">Available today</span><p class="dm-k">At this event</p><b>Find help today</b>'
          f'<span class="cn-sub">Local organizations are here until 3 PM. Tap one to see how they can help.</span><ul class="cn-spot">{spot}</ul></div>')
    p2 = f'<div class="dm-ptop">Organization</div><div class="eg-pprof" data-phone-profile>{_org_html(by["pantry"])}</div>'
    phones = f'<div class="dm-phones eg-phones">{_phone(p1, "p1")}{_phone(p2, "p2")}</div>'
    tpl = "".join(f'<template data-profile="{o[0]}">{_org_html(o)}</template>' for o in ORGS)
    names = "".join(f'<template data-oname="{o[0]}">{o[1]}|{o[4]}</template>' for o in ORGS)
    legend = _legend('Fictional guide and organizations. The &ldquo;Find help today&rdquo; spotlight, organization profiles and saved resources work inside VYBX Live events today. '
                     'The year-round guide, &ldquo;Before you go&rdquo; details, Quick exit and partner updates are <span class="dm-concept">Concept</span>.')
    return f'<div class="dm dm-stage-eng dm-stage-cn" data-demo data-connect>{desk}{phones}{tpl}{names}</div>{legend}'

CONNECT_JS = """<script>(function(){document.querySelectorAll('[data-connect]').forEach(function(d){
var toast=d.querySelector('.eg-toast'),tt;
function say(m){if(!toast)return;toast.textContent=m;toast.hidden=false;clearTimeout(tt);tt=setTimeout(function(){toast.hidden=true;},3200);}
function tpl(id){var t=d.querySelector('template[data-profile="'+id+'"]');return t?t.innerHTML:'';}
var saved=[],list=d.querySelector('[data-dir-list]'),det=d.querySelector('[data-dir-detail]'),body=d.querySelector('[data-detail-body]'),phone=d.querySelector('[data-phone-profile]');
function sync(){d.querySelectorAll('[data-save]').forEach(function(b){var on=saved.indexOf(b.getAttribute('data-save'))>-1;b.setAttribute('aria-pressed',on?'true':'false');b.textContent=on?'Saved \\u2713':'Save';});
 var n=d.querySelector('[data-saved-n]');if(n)n.textContent=saved.length;var ul=d.querySelector('[data-saved-list]'),em=d.querySelector('[data-saved-empty]');
 if(ul){ul.innerHTML=saved.map(function(id){var p=d.querySelector('template[data-oname="'+id+'"]').innerHTML.split('|');return '<li data-open="'+id+'"><div><b>'+p[0]+'</b><span>'+p[1]+'</span></div><em>Open</em></li>';}).join('');}
 if(em)em.hidden=saved.length>0;}
function selectTab(k){var t=d.querySelector('[role=tab][data-tab="'+k+'"]');if(t)t.click();}
function open(id){body.innerHTML=tpl(id);list.hidden=true;det.hidden=false;if(phone)phone.innerHTML=tpl(id);selectTab('find');sync();}
d.addEventListener('click',function(e){
 var x=e.target.closest('[data-quick-exit]');if(x&&d.contains(x)){e.preventDefault();window.location.replace('https://weather.com/');return;}
 var m=e.target.closest('[data-demo-msg]');if(m&&d.contains(m)){e.preventDefault();say(m.getAttribute('data-demo-msg'));return;}
 var s=e.target.closest('[data-save]');if(s&&d.contains(s)){var id=s.getAttribute('data-save'),i=saved.indexOf(id);if(i>-1){saved.splice(i,1);say('Removed from saved resources.');}else{saved.push(id);say('Saved for this sample. Saves reset when you leave the page.');}sync();return;}
 var o=e.target.closest('[data-open]');if(o&&d.contains(o)){open(o.getAttribute('data-open'));}});
var back=d.querySelector('[data-back]');if(back)back.addEventListener('click',function(){det.hidden=true;list.hidden=false;});
var q=d.querySelector('.cn-search'),cat='',chips=d.querySelectorAll('.cn-filters button'),empty=d.querySelector('[data-dir-list] .eg-empty');
function filt(){var s=(q.value||'').toLowerCase().trim(),n=0;d.querySelectorAll('[data-dir-list] .eg-card').forEach(function(c){var ok=(!cat||c.getAttribute('data-cat')===cat)&&(!s||s.split(/\\s+/).every(function(w){return c.getAttribute('data-search').indexOf(w)>-1;}));c.hidden=!ok;if(ok)n++;});empty.hidden=n>0;}
if(q)q.addEventListener('input',filt);
chips.forEach(function(c){c.addEventListener('click',function(){chips.forEach(function(x){x.classList.toggle('on',x===c);});cat=c.getAttribute('data-cat');filt();});});
sync();});})();</script>"""


DEMO_JS = """<script>(function(){document.querySelectorAll('[data-demo]').forEach(function(d){
var tabs=[].slice.call(d.querySelectorAll('[role=tab]'));
function sel(t){tabs.forEach(function(x){var on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;var p=d.querySelector('#'+x.getAttribute('aria-controls'));if(p)p.hidden=!on;});}
tabs.forEach(function(t,i){t.addEventListener('click',function(){sel(t);});t.addEventListener('keydown',function(e){var n=null;if(e.key==='ArrowRight')n=tabs[(i+1)%tabs.length];if(e.key==='ArrowLeft')n=tabs[(i-1+tabs.length)%tabs.length];if(n){e.preventDefault();sel(n);n.focus();}});});
d.querySelectorAll('[data-goto]').forEach(function(b){b.addEventListener('click',function(){var t=d.querySelector('[role=tab][data-tab="'+b.getAttribute('data-goto')+'"]');if(t){sel(t);t.focus();}});});
d.querySelectorAll('.dm-save').forEach(function(b){b.addEventListener('click',function(){var s=b.classList.toggle('on');b.textContent=s?'Saved':'Save';});});
});})();</script>"""
