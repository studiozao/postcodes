"""Generates the Local economic prosperity microsite as static HTML.
Placeholders in [square brackets] are kept verbatim and highlighted."""
import html, re, os, sys

OUT = sys.argv[1]
from urllib.parse import quote as _q
CONNECT_INVITE = "mailto:hello@studiozao.com?subject=Connect%20invite"
EMAIL = "hello@studiozao.com"

# ---- BANNER: the one place to change the top-of-page banner ----
# Swap these for the next Connect once it has happened. Set BANNER_TEXT to ""
# to hide the banner on every page.
BANNER_TEXT = "Join us in February for IMPACT Tamworth: reflections on place-based growth."
BANNER_LINK_TEXT = "Register →"
# Registration link for the February Connect: the one place to paste it. "#" = not ready yet
# (the banner, hero button and ticket Register buttons then do nothing when clicked).
CONNECT_REGISTER_URL = "#"
BANNER_URL = CONNECT_REGISTER_URL

# ---- CONNECTS: the one place to update the events section ----
# Times are UK time. The countdown and the hero "Next" chip switch off by themselves after NEXT_END.
NEXT_CONNECT = {
    # Postponed from 15 December; set start/end (UTC) once the February date is fixed to turn the countdown back on.
    "day": "Feb", "month": "Date TBC", "weekday": "2027",
    "when": "Date to be confirmed · Online",
    "start": None, "end": None,
    "title": "Introducing Place-Based Growth: Prosperity in Every Postcode",
    "blurb": "A fireside chat with Klaudia Wheeldon, Economic Development Officer at Tamworth Borough Council, on IMPACT Tamworth, and a first look at Place-Based Growth for 2027.",
    "url": CONNECT_REGISTER_URL,
    "chip": "Next: February",
    "button": "Join us in February",
}
LATER_CONNECTS = {
    "title": "Monthly Connects from February 2027",
    "blurb": "A new monthly series. Dates and topics coming soon.",
}

# ---- SUBSCRIBE: Google Form for Connect invites and updates ----
SUBSCRIBE_URL = "https://docs.google.com/forms/d/1c-7ZxMgOO0tVIf17uW0Oh1f76wyphYaiqWkgw2KnU10/viewform"

# ---- HERO BACKGROUND: faded photo behind the hero (file in assets/photos/, None = plain white) ----
HERO_BG = "hero-torbay-pitch.jpg"

# ---- HERO LINKS ----
# Chris's Calendly: the one constant for both "Book a conversation" buttons.
# "#" until the link is sent; it does nothing when clicked until then.
CHRIS_CALENDLY_URL = "https://calendly.com/chris-studio-zao/call"
EVENT_URL = BANNER_URL


def ext_attrs(url):
    """Open real links in a new tab; leave the '#' placeholder alone."""
    return '' if url == "#" or url.startswith("mailto:") else ' target="_blank" rel="noopener noreferrer"'


def t(s):
    """Escape text and highlight [placeholders]."""
    s = html.escape(s, quote=False)
    return re.sub(r"\[([^\]]+)\]", r'<span class="placeholder">[\1]</span>', s)


FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,100..125,500..900;1,100..125,500..900&display=swap" rel="stylesheet">'
         '<link rel="preconnect" href="https://api.fontshare.com">'
         '<link href="https://api.fontshare.com/v2/css?f[]=satoshi@400,500,700&display=swap" rel="stylesheet">')


def head(title, desc, root):
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{FONTS}
<link rel="stylesheet" href="{root}styles.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body id="top">
<a class="skip" href="#main">Skip to content</a>
"""


def nudge(label):
    """Wrap a trailing arrow so it can nudge gently."""
    label = html.escape(label)
    if label.endswith("→"):
        return label[:-1] + '<span class="nudge" aria-hidden="true">→</span>'
    return label


def banner():
    if not BANNER_TEXT:
        return ""
    return f"""<div class="banner">
  <p>{html.escape(BANNER_TEXT)} <a href="{BANNER_URL}"{ext_attrs(BANNER_URL)}>{nudge(BANNER_LINK_TEXT)}</a></p>
</div>
"""


def header(root):
    return banner() + f"""<header class="site-header">
  <div class="wrap bar">
    <div class="brand-group">
      <a class="brand" href="https://studiozao.com" aria-label="Studio Zao home"><img src="{root}assets/studiozao-logo.png" alt="Studio Zao" width="113" height="35"></a>
      <span class="brand-label">Place-based growth</span>
    </div>
    <nav aria-label="Main">
      <a href="#how">How we work</a>
      <a href="#work">Our work</a>
      <a href="#connects">Connects</a>
      <a class="btn btn-small" href="#contact">Get in touch</a>
    </nav>
  </div>
</header>
"""


def footer():
    return f"""<footer class="site-footer">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <a href="https://studiozao.com" aria-label="Studio Zao home"><img src="assets/studiozao-logo.png" alt="Studio Zao" width="113" height="35"></a>
      <p>Place-based growth</p>
      <p class="foot-tag">Prosperity in every postcode.</p>
    </div>
    <div class="foot-col">
      <p class="foot-h">This page</p>
      <a href="#how">How we work</a>
      <a href="#work">Our work</a>
      <a href="#connects">Connects</a>
      <a href="#contact">Get in touch</a>
    </div>
    <div class="foot-col">
      <p class="foot-h">Contact</p>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      <a href="{SUBSCRIBE_URL}" target="_blank" rel="noopener noreferrer">Subscribe to updates →</a>
      <p>Studio Zao, London</p>
    </div>
    <div class="foot-col">
      <p class="foot-h">More from Studio Zao</p>
      <a href="https://studiozao.com">studiozao.com</a>
      <a href="https://nss.studiozao.com">Next Steps Studios</a>
      <a href="https://create-east-sussex.studiozao.com/">Create East Sussex</a>
    </div>
  </div>
  <div class="wrap foot-base">
    <p>© 2026 Studio Zao</p>
    <a href="#top">Back to top ↑</a>
  </div>
</footer>
<script src="assets/site.js" defer></script>
</body>
</html>
"""


STRANDS = [
    {"id": "business", "name": "Business Support",
     "intro": "Programmes that help local businesses start, grow and adopt new tools, including practical AI. Support can be built around a sector or a local cluster of businesses. Growing businesses create jobs for people leaving skills programmes."},
    {"id": "skills", "name": "Skills and Employment",
     "intro": "Programmes that build entrepreneurial skills and connect people to employers and real work. Around a quarter of our last cohort want to start ventures of their own."},
    {"id": "community", "name": "Strategy, Community and Capability",
     "intro": "Strategy and co-design that bring residents, businesses and partners into shaping services, places and plans. We build the capability of council teams to keep working this way, and it shows which support people will actually use."},
]

# ---- OUR WORK: the case study cards, in page order ----
# photo: file in assets/photos/ (None = coloured header block with the place name).
# Set "hidden": True to switch a card off without deleting it.
WORK = [
    # Photo source: https://unsplash.com/photos/white-sailboat-on-sea-under-blue-sky-during-daytime-wxSOBER5Sgc
    # "Torbay Harbour", Torquay, UK. Photographer: Sam Clarke. Published 30 November 2020.
    # Licence: Unsplash License (https://unsplash.com/license), free commercial use, no permission needed.
    {"id": "torbay", "tag": "Business Support", "place": "Torbay", "title": "IMPACT Torbay", "photo": "card-impact-torbay-harbour.jpg", "alt": "A sailboat in front of the harbour and town, Torbay",
     "funder": "Commissioned by Torbay Council through the UK Shared Prosperity Fund.",
     "did": "Hackathons, accelerators and seed grants for local businesses, 2023 to 2025.",
     "outcome": "100+ businesses supported, 18 new jobs, £150,000 in grants.",
     "link": ("See the programme →", "https://www.torbay.gov.uk/news/tda-3055/")},
    {"id": "tamworth", "tag": "Business Support", "place": "Tamworth", "title": "IMPACT Tamworth", "photo": "card-impact-tamworth.jpg", "alt": "A speaker presents at an IMPACT Tamworth presentation workshop",
     "funder": "Commissioned by Tamworth Borough Council through the UK Shared Prosperity Fund.",
     "did": "An investment readiness programme, ending in Tamworth's first investor pitch day.",
     "outcome": "12 businesses completed, 7 pitched, and over £750,000 secured, in progress or applied for."},
    {"id": "croydon", "tag": "Business Support", "place": "Croydon", "title": "IMPACT Croydon", "photo": "card-impact-croydon.jpg", "alt": "A participant smiles during an IMPACT Croydon session at a Croydon library",
     "funder": "Commissioned by Croydon Council through the UK Shared Prosperity Fund.",
     "did": "Innovation support for Croydon's night-time economy, 2024 to 2025. Bootcamps, one to one Innovation Labs and consultation with more than 20 local hospitality and leisure businesses.",
     "outcome": "37 businesses and 33 potential entrepreneurs supported, 8 jobs created and 16 safeguarded.",
     "link": ("Visit IMPACT Croydon →", "https://www.impactcroydon.co.uk/")},
    {"id": "east-sussex", "tag": "Business Support", "place": "East Sussex", "title": "Create East Sussex", "photo": "card-create-east-sussex.jpg", "alt": "Creative business owners at the Create East Sussex launch Connect",
     "funder": "Commissioned by the Sussex and Brighton Strategic Authority and East Sussex County Council.",
     "did": "Free workshops and one to one mentoring for creative businesses.",
     "outcome": "36 businesses supported so far, ahead of target.",
     "link": ("See the programme →", "https://create-east-sussex.studiozao.com/")},
    {"id": "south-london", "tag": "Skills and Employment", "place": "South London", "title": "Next Steps Studios", "photo": "card-next-steps-studios.jpg", "alt": "Graduates in a Next Steps Studios session",
     "funder": "Commissioned by the South London Partnership and the Mayor of London.",
     "did": "Graduates built AI prototypes on live briefs from Peabody, Unilever and EY Foundation.",
     "outcome": "13 of 14 completed, each with a CV, digital badge and next steps plan.",
     "link": ("See the programme →", "https://nss.studiozao.com")},
    # Photo source: https://unsplash.com/photos/people-sitting-at-tables-outside-a-coffee-and-donuts-stand-SbZCIqnrknA (Old Spitalfields Market, Tower Hamlets)
    # Photographer: [confirm name from the Unsplash page]. Licence: Unsplash License (https://unsplash.com/license), free commercial use, no permission needed.
    {"id": "tower-hamlets", "tag": "Skills and Employment", "place": "Tower Hamlets", "title": "Women Mean Business", "photo": "card-women-mean-business.jpg", "alt": "People eating at tables beside a coffee stand in Old Spitalfields Market, Tower Hamlets.",
     "funder": "Commissioned by Tower Hamlets Council.",
     "did": "Coaching, workshops and peer support for women starting businesses.",
     "outcome": "179 applications, and 51 of 52 completed.",
     "note": "Delivered by Sara Carter, now Associate Director at Studio Zao."},
    {"id": "slp-retrofit", "tag": "Strategy, Community and Capability", "place": "South London", "title": "South London: Toward a Roadmap for Retrofit", "photo": "card-south-london-retrofit.jpg", "alt": "Partners in discussion at round tables during the South London retrofit roundtable",
     "funder": "Commissioned by the South London Partnership.",
     "did": "A roundtable of 50+ partners, turned into a published roadmap.",
     "outcome": "Now guides the Partnership's retrofit priorities.",
     "link": ("Read about the roadmap →", "https://big-knowledge.co.uk/news/new-retrofit-report-set-to-stimulate-further-discussions-on-how-to-deliver-a-net-zero-south-london/")},
    {"id": "community-led", "tag": "Strategy, Community and Capability", "place": "Torbay", "title": "Community hackathons, Torbay", "photo": "card-torbay-paddleboarding-hack.jpg", "alt": "Residents and business owners at the Torbay paddleboarding hack",
     "funder": "Commissioned by Torbay Council, as part of IMPACT Torbay.",
     "did": "Hacks with Torbay's paddleboarding and creative communities.",
     "outcome": "A new paddleboarding CIC, a World Championships bid won, and a funded creative cluster."},
]

# card id -> place, so postcode tiles and map pins can show every card for a place
CARD_PLACE = {c["id"]: c["place"] for c in WORK}
# first visible card for each place: tiles and map pins scroll there
PLACE_FIRST = {}
for _c in WORK:
    if not _c.get("hidden"):
        PLACE_FIRST.setdefault(_c["place"], _c["id"])

STRAND_CLASS = {"Business Support": "s-biz", "Skills and Employment": "s-skills",
                "Strategy, Community and Capability": "s-comm"}


def funder_line(text):
    m = re.match(r"(Funded by|Commissioned by) (.*)", text)
    if not m:
        return t(text)
    return f"<strong>{m.group(1)}</strong> {t(m.group(2))}"


def work_card(c):
    hidden = ' data-hidden="true"' if c.get("hidden") else ""
    if c.get("photo"):
        media = (f'<div class="card-media"><img src="assets/photos/{c["photo"]}" alt="{html.escape(c["alt"])}" '
                 f'loading="lazy" width="800" height="500"></div>')
    else:
        media = f'<div class="card-media card-block {STRAND_CLASS.get(c["tag"], "")}"><span>{t(c["place"])}</span></div>'
    extra = ""
    if c.get("note"):
        extra += f'\n      <p class="supported">{t(c["note"])}</p>'
    if c.get("link"):
        label, href = c["link"]
        extra += f'\n      <a class="ext" href="{href}" target="_blank" rel="noopener noreferrer">{t(label)}</a>'
    return f"""<article class="work-card reveal" id="{c['id']}" data-strand="{html.escape(c['tag'])}" data-place="{html.escape(c['place'])}"{hidden}>
    {media}
    <div class="card-body">
      <p class="tag">{t(c['tag'])}</p>
      <h3>{t(c['title'])}</h3>
      <p class="funder">{funder_line(c['funder'])}</p>
      <p class="did">{t(c['did'])}</p>
      <p class="outcome">{t(c['outcome'])}</p>{extra}
      <a class="back-top" href="#top">Back to top ↑</a>
    </div>
  </article>"""


# "See our work" strip: one pill per visible case study card.
PLACES = [
    ("IMPACT Torbay", "torbay"),
    ("IMPACT Tamworth", "tamworth"),
    ("IMPACT Croydon", "croydon"),
    ("Create East Sussex", "east-sussex"),
    ("Next Steps Studios", "south-london"),
    ("Women Mean Business", "tower-hamlets"),
    ("South London Retrofit Roadmap", "slp-retrofit"),
    ("Community hackathons", "community-led"),
]


def place_item(name, anchor):
    if anchor:
        return f'<li><a href="#{anchor}">{name}</a></li>'
    return ('<li><!-- TODO: make this a link to #tower-hamlets once the case study is filled in -->'
            f'<span>{name}</span></li>')

# ---------- index ----------
# ---- POSTCODE TILES (hero): add more here later ----
# (postcode district, place shown under it, case study anchor)
POSTCODES = [
    ("TQ1", "Torbay", "torbay"),
    ("B79", "Tamworth", "tamworth"),
    ("BN7", "East Sussex", "east-sussex"),
    ("SW11", "South London", "south-london"),
    ("CR0", "Croydon", "croydon"),
    ("E14", "Tower Hamlets", "tower-hamlets"),
    ("L20", "Sefton", None),     # None = not clickable
    ("BL1", "Bolton", None),
    ("LU1", "Luton", None),
]

UK_PATH = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "uk-path.txt")).read()

# Map dots: (label, anchor or None, x, y, label x, label y, text anchor)
MAP_DOTS = [
    ("Sefton", None, 156.3, 296.9, 112, 268, "end"),
    ("Bolton", None, 173.3, 290.6, 190, 280, "start"),
    ("Tamworth", "tamworth", 195.7, 340.2, 210, 344, "start"),
    ("Luton", None, 234.3, 379.4, 300, 350, "start"),
    ("Tower Hamlets", "tower-hamlets", 246.1, 398.2, 300, 375, "start"),
    ("South London", "south-london", 241.8, 401.3, 300, 402, "start"),
    ("Croydon", "croydon", 244.0, 406.0, 300, 428, "start"),
    ("East Sussex", "east-sussex", 247.3, 431.9, 300, 456, "start"),
    ("Torbay", "torbay", 140.0, 453.5, 154, 474, "start"),
]


def map_dot(i, label, anchor, x, y, lx, ly, ta):
    leader = ""
    if abs(lx - x) > 30:
        end_x = lx - 6 if ta == "start" else lx + 6
        leader = f'<path class="leader" d="M{x} {y} L{end_x} {ly - 4}"/>'
    inner = (f'{leader}<circle class="pulse" cx="{x}" cy="{y}" r="6"/>'
             f'<circle class="dot" cx="{x}" cy="{y}" r="6"/>'
             f'<text x="{lx}" y="{ly}" text-anchor="{ta}">{label}</text>')
    if anchor:
        place = CARD_PLACE[anchor]
        return f'<a class="map-dot" data-i="{i}" href="#{PLACE_FIRST[place]}" data-place="{place}" aria-label="{label}: see our work in {place}">{inner}</a>'
    return f'<g class="map-dot is-plain" data-i="{i}" role="img" aria-label="{label}">{inner}</g>'


UK_MAP = (f'<svg class="uk-map" viewBox="-40 0 560 482" role="img" aria-label="Map of the UK showing where we have worked">'
          f'<path class="uk" d="{UK_PATH}"/>'
          + "".join(map_dot(i, *d) for i, d in enumerate(MAP_DOTS)) + '</svg>')

VENN = """<svg class="venn" viewBox="0 0 400 380" role="img" aria-label="Business Support, Skills and Employment, and Strategy, Community and Capability overlap in your area">
          <circle class="c c1" data-s="1" cx="140" cy="140" r="112"/>
          <circle class="c c2" data-s="2" cx="260" cy="140" r="112"/>
          <circle class="c c3" data-s="3" cx="200" cy="244" r="112"/>
          <text class="n n1" x="98" y="118">01</text>
          <text class="n n2" x="302" y="118">02</text>
          <text class="n n3" x="200" y="318">03</text>
          <text class="mid" x="200" y="184">Your area</text>
        </svg>"""

# ---- PHOTO BAND: three approved photos (None = placeholder block until approved) ----
PHOTO_BAND = [
    ("band-torbay-workshop.jpg", "Business owners working at round tables during an IMPACT Torbay workshop"),
    ("band-nss-group.jpg", "Next Steps Studios graduates and partners together after a session"),
    ("band-nss-fireside.jpg", "Next Steps Studios graduates at a fireside chat"),
]

# ---- WHO LEADS THIS WORK ----
LEADS = [
    {"name": "Chris Baker", "role": "Director, Studio Zao", "photo": "lead-chris-baker.jpg",
     "linkedin": "https://www.linkedin.com/in/chris-baker-b7ab5484/",
     "bio": "Chris is a Director at Studio Zao and an innovation specialist who helps organisations turn ideas into real business outcomes. In place-based growth, he leads our work with councils and strategic authorities, from IMPACT Torbay and IMPACT Tamworth to Create East Sussex and Next Steps Studios."},
    {"name": "Sara Carter", "role": "Associate Director, Studio Zao", "photo": "lead-sara-carter.jpg",
     "linkedin": "https://www.linkedin.com/in/sarahobbin/",
     "bio": "Sara is an Associate Director at Studio Zao, with more than eight years in community engagement, business support and inclusive growth, mainly in east London. In place-based growth, she leads our community engagement work, making sure programmes reach the residents and businesses who rarely take part."},
]


def band_item(ph):
    if ph:
        f, alt = ph
        return f'<figure><img src="assets/photos/{f}" alt="{html.escape(alt)}" loading="lazy"></figure>'
    return '<figure class="ph-photo" aria-hidden="true"></figure>'


def lead_card(l):
    if l["photo"]:
        img = f'<img src="assets/photos/{l["photo"]}" alt="{html.escape(l["name"])}, {html.escape(l["role"])}" loading="lazy">'
    else:
        img = '<div class="ph-photo" aria-hidden="true"></div>'
    link = (f'\n        <a class="btn btn-ghost btn-small lead-link" href="{l["linkedin"]}" target="_blank" rel="noopener noreferrer" aria-label="{html.escape(l["name"])} on LinkedIn (opens in a new tab)">LinkedIn →</a>'
            if l.get("linkedin") else "")
    return f"""<article class="lead reveal">
        <div class="lead-photo">{img}</div>
        <h3>{html.escape(l['name'])}</h3>
        <p class="lead-role">{html.escape(l['role'])}</p>
        <p>{html.escape(l['bio'])}</p>{link}
      </article>"""


p = [head("Place-based growth | Studio Zao",
          "We help councils and strategic authorities design and launch business support, skills and community programmes, on the ground and accelerated by AI.", ""),
     header("")]

def tile(i, c, n, a):
    inner = f'<span class="code">{c}</span><span class="pl">{n}</span>'
    if a:
        place = CARD_PLACE[a]
        return f'<li class="tile t{i}"><a href="#{PLACE_FIRST[place]}" data-place="{place}" aria-label="{c}, {n}: see our work in {place}">{inner}</a></li>'
    return f'<li class="tile t{i} is-plain"><span class="tile-in" role="img" aria-label="{c}, {n}">{inner}</span></li>'


tiles = "".join(tile(i, *pc) for i, pc in enumerate(POSTCODES))

p.append(f"""<main id="main">
<section class="hero{' has-bg' if HERO_BG else ''}"{f' style="--hero-bg: url(assets/photos/{HERO_BG})"' if HERO_BG else ''}>
  <div class="wrap">
    <p class="eyebrow-line">A Studio Zao service</p>
    <p class="hero-title">Place-based growth</p>
    <div class="hero-body">
      <div class="hero-copy">
        <h1 class="hero-sub">What could growth look like <span class="accent">in your area?</span></h1>
        <p class="lede">We help councils and strategic authorities turn local growth plans into programmes that people use. We design Business Support, Skills and Employment, and Strategy, Community and Capability together, because residents experience them as one place. Our team works on the ground, from first brief to launch, and uses AI to move faster. You set the ambition for your area. We'll launch it for you.</p>
        <p class="tagline">Prosperity in every postcode.</p>
        <a class="connect-chip" href="#connects"{f' data-end="{NEXT_CONNECT["end"]}"' if NEXT_CONNECT["end"] else ""}><span class="live" aria-hidden="true"></span>Connects<span class="chip-next"> · {NEXT_CONNECT['chip']}</span><span class="chip-arrow" aria-hidden="true">↓</span></a>
        <div class="actions">
          <a class="btn" href="{CHRIS_CALENDLY_URL}"{ext_attrs(CHRIS_CALENDLY_URL)}>Book a conversation</a>
          <a class="btn btn-ghost" href="{EVENT_URL}"{ext_attrs(EVENT_URL)}>{html.escape(NEXT_CONNECT['button'])}</a>
        </div>
      </div>
      <ul class="tiles" aria-label="Postcodes where we have delivered work">{tiles}</ul>
    </div>
  </div>
</section>

<section class="proof-strip" aria-label="Results so far">
  <div class="wrap">
    <ul class="proofs">
      <li class="reveal"><span class="big-num" data-count="100" data-suffix="+">100+</span><span class="pl">businesses supported in Torbay</span></li>
      <li class="reveal"><span class="big-num" data-count="750000" data-prefix="£" data-suffix="+">£750,000+</span><span class="pl">investment secured, in progress or applied for in Tamworth</span></li>
      <li class="reveal"><span class="big-num" data-count="93" data-suffix="%">93%</span><span class="pl">graduates completed Next Steps Studios</span></li>
    </ul>
    <p class="trusted reveal">Trusted by Torbay Council, Tamworth Borough Council, Croydon Council, East Sussex County Council and the South London Partnership.</p>
  </div>
</section>

<section class="section tint" id="who">
  <div class="wrap split">
    <div class="who-side">
      <h2 class="eyebrow reveal">Who we are</h2>
      <div class="map-wrap reveal">{UK_MAP}</div>
    </div>
    <div class="reveal">
      <p class="big">Studio Zao is an entrepreneurial, delivery-led partner for the UK's public authorities. We propose what others don't, then we deliver it. We take ideas from first brief to launch, and we stay on the ground until they work. From Torbay to Tamworth, councils and strategic authorities work with us to design and run programmes with local businesses and residents.</p>
      <p class="who-line">Place-based growth starts with the place: its businesses, its residents and what they need next.</p>
      <div class="work-in">
        <p class="work-in-label">See our work:</p>
        <ul class="places">{''.join(place_item(n, a) for n, a in PLACES)}</ul>
      </div>
    </div>
  </div>
</section>

<section class="photo-band" aria-label="Photos from our programmes">
  <div class="band-row">
    {"".join(band_item(ph) for ph in PHOTO_BAND)}
  </div>
</section>

<section class="section tint" id="leads">
  <div class="wrap">
    <h2 class="reveal">Who leads this work</h2>
    <div class="leads">
      {"".join(lead_card(l) for l in LEADS)}
    </div>
  </div>
</section>

<section class="section" id="how">
  <div class="wrap">
    <p class="label reveal">How we work</p>
    <h2 class="reveal">Residents see one place. So do we.</h2>
    <p class="section-intro reveal">Councils often fund Business Support, Skills and Employment, and Strategy, Community and Capability separately. Residents experience them as one place, so we design each strand to strengthen the others.</p>
    <div class="offer">
      <div class="venn-wrap reveal">
        {VENN}
      </div>
      <div>
        <ol class="strand-list">
""")
for i, s in enumerate(STRANDS, 1):
    p.append(f"""          <li class="strand-item s{i} reveal" id="{s['id']}" data-s="{i}" tabindex="0">
            <span class="dot" aria-hidden="true">0{i}</span>
            <div>
              <h3>{t(s['name']).replace('co-design', '<span class="nowrap">co-design</span>')}</h3>
              <p>{t(s['intro'])}</p>
            </div>
          </li>
""")
p.append(f"""        </ol>
        <p class="closing reveal">Whichever strand you start with, we design it to connect to the others.</p>
      </div>
    </div>
  </div>
</section>

<section class="section tint work" id="work">
  <div class="wrap">
    <p class="label reveal">Our work</p>
    <h2 class="reveal">Where we've delivered growth so far</h2>
    <p class="section-intro reveal">Business Support, Skills and Employment, and Strategy, Community and Capability work best together. Here is some of what we have delivered across the UK.</p>
    <div class="filters reveal" role="group" aria-label="Filter case studies">
      <button type="button" class="filter is-on" data-filter="all" aria-pressed="true">All</button>
      <button type="button" class="filter" data-filter="Business Support" aria-pressed="false">Business Support</button>
      <button type="button" class="filter" data-filter="Skills and Employment" aria-pressed="false">Skills and Employment</button>
      <button type="button" class="filter" data-filter="Strategy, Community and Capability" aria-pressed="false">Strategy, Community and Capability</button>
    </div>
    <div class="work-grid">
  {"".join(work_card(c) for c in WORK)}
    </div>
  </div>
</section>

<section class="section connects" id="connects">
  <div class="wrap">
    <p class="label reveal">Connects</p>
    <h2 class="reveal">Peer-led sessions on local growth</h2>
    <p class="section-intro reveal">Connects are relaxed, peer-led online sessions for people working in economic development, business support and local growth. Share what is working, hear from councils and partners, and connect with others in this space.</p>
    <div class="tickets">
      <article class="ticket reveal"{f' data-start="{NEXT_CONNECT["start"]}" data-end="{NEXT_CONNECT["end"]}"' if NEXT_CONNECT["start"] else ""}>
        <div class="stub">
          <span class="wd">{NEXT_CONNECT['weekday']}</span>
          <span class="dd">{NEXT_CONNECT['day']}</span>
          <span class="mm">{NEXT_CONNECT['month']}</span>
        </div>
        <div class="tbody">
          {'<p class="countdown" hidden><span class="live" aria-hidden="true"></span><span class="cd-text"></span></p>' if NEXT_CONNECT["start"] else ""}
          <h3>{html.escape(NEXT_CONNECT['title'])}</h3>
          <p class="when">{html.escape(NEXT_CONNECT['when'])}</p>
          <p>{html.escape(NEXT_CONNECT['blurb'])}</p>
          <a class="btn" href="{NEXT_CONNECT['url']}"{ext_attrs(NEXT_CONNECT['url'])}>Register <span class="nudge" aria-hidden="true">→</span></a>
        </div>
      </article>
      <article class="ticket ticket-soon reveal">
        <div class="stub">
          <span class="wd">2027</span>
          <span class="dd">Feb</span>
          <span class="mm">onwards</span>
        </div>
        <div class="tbody">
          <span class="stamp" aria-hidden="true">Coming soon</span>
          <h3>{html.escape(LATER_CONNECTS['title'])}</h3>
          <p>{html.escape(LATER_CONNECTS['blurb'])}</p>
          <a class="btn btn-ghost" href="{CONNECT_INVITE}">Ask for a Connect invite</a>
        </div>
      </article>
    </div>
    <div class="subscribe reveal">
      <span class="sub-icon" aria-hidden="true">✉</span>
      <div class="sub-text">
        <h3>Never miss a Connect</h3>
        <p>Get the next invite in your inbox, plus the occasional update on what we are learning about local growth.</p>
      </div>
      <a class="btn" href="{SUBSCRIBE_URL}" target="_blank" rel="noopener noreferrer">Subscribe <span class="nudge" aria-hidden="true">→</span></a>
    </div>
  </div>
</section>

<section class="cta" id="contact">
  <div class="wrap">
    <h2>Let's talk about your area</h2>
    <p class="lede">Tell us what you want to change in your area. We'll tell you honestly whether we can help, and what has worked elsewhere.</p>
    <div class="actions">
      <a class="btn btn-light" href="{CHRIS_CALENDLY_URL}"{ext_attrs(CHRIS_CALENDLY_URL)}>Book a conversation</a>
      <a class="btn btn-ghost-light" href="{CONNECT_INVITE}">Ask for a Connect invite</a>
    </div>
    <p class="email-line">Or email us at <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
</section>
</main>
""")
p.append(footer())
open(os.path.join(OUT, "index.html"), "w").write("".join(p))

open(os.path.join(OUT, ".nojekyll"), "w").write("")
print("built")
