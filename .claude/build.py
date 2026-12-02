"""Generates the Local economic prosperity microsite as static HTML.
Placeholders in [square brackets] are kept verbatim and highlighted."""
import html, re, os, sys

OUT = sys.argv[1]
from urllib.parse import quote as _q
CONNECT_INVITE = "mailto:marketing@studiozao.com?subject=Connect%20invite"
EMAIL = "marketing@studiozao.com"

# ---- BANNER: the one place to change the top-of-page banner ----
# After 15 December, swap these for the next Connect. Set BANNER_TEXT to ""
# to hide the banner on every page.
BANNER_TEXT = "Join us on 15 December for IMPACT Tamworth: reflections on place-based growth."
BANNER_LINK_TEXT = "Register →"
BANNER_URL = "https://calendly.com/studio_zao/place-based-growth-impact-tamworth-reflections"

# ---- CONNECTS: the one place to update the events section ----
# Times are UK time. The countdown and the hero "Next" chip switch off by themselves after NEXT_END.
NEXT_CONNECT = {
    "day": "15", "month": "Dec", "weekday": "Tue",
    "when": "12:00 to 13:00 UK time · Online",
    "start": "2026-12-15T12:00:00Z", "end": "2026-12-15T13:00:00Z",
    "title": "Introducing Place-Based Growth: Prosperity in Every Postcode",
    "blurb": "A fireside chat with Klaudia Wheeldon, Economic Development Officer at Tamworth Borough Council, on IMPACT Tamworth, and a first look at Place-Based Growth for 2027.",
    "url": "https://calendly.com/studio_zao/place-based-growth-impact-tamworth-reflections",
    "chip": "Next: 15 December",
}
LATER_CONNECTS = {
    "title": "Connects: January to March 2027",
    "blurb": "A new monthly series. Dates and topics coming soon.",
}

# ---- SUBSCRIBE: Google Form for Connect invites and updates ----
SUBSCRIBE_URL = "https://docs.google.com/forms/d/1c-7ZxMgOO0tVIf17uW0Oh1f76wyphYaiqWkgw2KnU10/viewform"

# ---- HERO LINKS ----
# Chris's 30-minute Calendly. "#" until he sets it up.
CHRIS_CALENDLY_URL = "mailto:marketing@studiozao.com?subject=30-minute%20call"  # swap for a Calendly link later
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
    {"id": "business", "name": "Business support",
     "intro": "Programmes that help local businesses start, grow and adopt new tools, including practical AI. Support can be built around a sector or a local cluster of businesses. Growing businesses create jobs for people leaving skills programmes."},
    {"id": "skills", "name": "Skills and employment",
     "intro": "Programmes that build entrepreneurial skills and connect people to employers and real work. Around a quarter of our last cohort want to start ventures of their own."},
    {"id": "community", "name": "Community engagement and co-design",
     "intro": "Engagement that brings residents into the design of services, places and plans, and leaves something behind. It shows which support people will actually use."},
]

# ---- OUR WORK: the six case study cards, in page order ----
# Anything in [square brackets] is a placeholder and is highlighted on the page.
# Set "hidden": True to switch a card off without deleting it.
WORK = [
    {"id": "torbay", "tag": "Business support", "place": "Torbay", "title": "Impact Torbay",
     "challenge": "Torbay needed new businesses, jobs and local innovation to keep talent and investment in the Bay.",
     "did": "From April 2023 to March 2025, we ran hackathons, seven week accelerators with seed grants, and community hacks for Torbay Council, funded by the UK Shared Prosperity Fund.",
     "outcome": "100+ businesses supported, £150,000 in grants, 18 new jobs and 18 new products and services."},
    {"id": "tamworth", "tag": "Business support", "place": "Tamworth", "title": "Impact Tamworth",
     "challenge": "Tamworth businesses lacked the introductions and confidence to raise investment, which tends to cluster around Birmingham and Coventry.",
     "did": "A free investment readiness programme for Tamworth Borough Council, funded by the UK Shared Prosperity Fund: two cohorts, three workshops each, three weeks of testing and Tamworth's first investor pitch day.",
     "outcome": "12 businesses completed, 7 pitched to investors, and over £750,000 of investment was secured, in progress or applied for.",
     "quote": ("Before attending the workshops, I felt like key pieces of the puzzle were missing. The guidance helped everything start to come together.",
               "Stacy Anderson, Parent with Confidence")},
    {"id": "east-sussex", "tag": "Business support", "place": "East Sussex", "title": "Create East Sussex",
     "challenge": "Creative businesses juggle client work with marketing, pricing and planning, and want more connections with each other.",
     "did": "Free two hour Connects across the county, plus up to six hours of free one to one mentoring for creative businesses.",
     "outcome": "36 creative businesses have already had two or more hours of support, ahead of the programme target.",
     "note": "Funded by the Sussex and Brighton Strategic Authority and East Sussex County Council. Managed by East Sussex County Council and delivered by Studio Zao.",
     "link": ("See the programme →", "https://create-east-sussex.studiozao.com/")},
    {"id": "south-london", "tag": "Skills and employment", "place": "South London", "title": "Next Steps Studios",
     "challenge": "Many recent graduates in South London were unsure what to do next, as entry-level roles shrink.",
     "did": "A free, three week, in-person programme at Clapham Junction in summer 2026. Teams built and tested ideas on real briefs from Peabody, Unilever and EY Foundation, used AI throughout, and pitched at a live showcase.",
     "outcome": "13 of 14 graduates completed, and every one left with a digital badge, a reviewed CV and a next steps plan.",
     "quote": ("The process of defining their brief was also genuinely useful for us at EY Foundation.",
               "Freya Mumford, Future of Work Strategy, EY Foundation"),
     "note": "Supported by the South London Partnership and the Mayor of London.",
     "link": ("See the programme →", "https://nss.studiozao.com")},
    {"id": "tower-hamlets", "tag": "Community engagement and co-design", "place": "Tower Hamlets", "title": "Community Toilet Scheme",
     "challenge": "Some older, disabled and less mobile residents avoided their high streets because they could not find a suitable toilet.",
     "did": "We engaged more than 1,000 residents, businesses and stakeholders through consultation and participatory mapping, then co-designed a scheme with local businesses for Tower Hamlets Council.",
     "outcome": "The scheme grew from zero to about 120 venues providing 468 toilets, with printed and online maps.",
     "note": "Delivered by Sara Carter, now Associate Director at Studio Zao.",
     "hidden": True},  # hidden for now; also re-add its strip button, E1 tile and map dot when unhiding
    {"id": "slp-retrofit", "tag": "Community engagement and co-design", "place": "South London",
     "title": "Green retrofit roadmap, South London Partnership",
     "challenge": "South London partners had no shared view on which retrofit levers to pull first to cut emissions by 2030.",
     "did": "We facilitated a roundtable of 50+ stakeholders at the University of Roehampton in May 2024, then turned it into a published roadmap.",
     "outcome": "The Partnership now uses the roadmap to set its retrofit priorities on skills, market demand and innovation.",
     "quote": ("Studio Zao are quick, responsive and work efficiently which was essential for this piece of work.",
               "Polly Persechino, Head of Economy, Skills and Employment, South London Partnership")},
    {"id": "community-led", "tag": "Community engagement and co-design", "place": "Torbay", "title": "Community hackathons, Torbay",
     "challenge": "Sectors such as watersports and the creative industries were poorly served by traditional business support.",
     "did": "We ran community hackathons, including a Stand Up Paddleboarding Hack in March 2024 and a Creatives Hack in July 2024 with 40+ creatives.",
     "outcome": "The paddleboarding community set up a CIC and won the bid to host the SUP World Championships, and the creatives set up a funded, member-led cluster."},
]


# Quotes stay in the WORK data above; set to True to show them on the cards again.
SHOW_QUOTES = False


def work_card(c):
    hidden = ' data-hidden="true"' if c.get("hidden") else ""
    extra = ""
    if SHOW_QUOTES and c.get("quote"):
        q, who = c["quote"]
        extra += (f'\n    <blockquote class="proof" data-quote><p>“{t(q)}”</p>'
                  f'<footer>{t(who)}</footer></blockquote>')
    if c.get("note"):
        extra += f'\n    <p class="supported">{t(c["note"])}</p>'
    if c.get("link"):
        label, href = c["link"]
        extra += f'\n    <a class="ext" href="{href}" target="_blank" rel="noopener noreferrer">{t(label)}</a>'
    return f"""<article class="work-card reveal" id="{c['id']}" data-strand="{html.escape(c['tag'])}"{hidden}>
    <p class="tag">{t(c['tag'])}</p>
    <p class="place">{t(c['place'])}</p>
    <h3>{t(c['title'])}</h3>
    <dl>
      <dt>The challenge</dt><dd>{t(c['challenge'])}</dd>
      <dt>What we did</dt><dd>{t(c['did'])}</dd>
      <dt>Outcome</dt><dd>{t(c['outcome'])}</dd>
    </dl>{extra}
    <a class="back-top" href="#top">Back to top ↑</a>
  </article>"""


# "See our work" strip: one pill per visible case study card.
PLACES = [
    ("Impact Torbay", "torbay"),
    ("Impact Tamworth", "tamworth"),
    ("Create East Sussex", "east-sussex"),
    ("Next Steps Studios", "south-london"),
    ("Green retrofit roadmap", "slp-retrofit"),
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
    ("TQ5", "Torbay", "torbay"),
    ("B79", "Tamworth", "tamworth"),
    ("BN7", "East Sussex", "east-sussex"),
    ("SW11", "South London", "south-london"),
    ("SE1", "South London", "south-london"),
    ("CR0", "South London", "slp-retrofit"),
    ("KT1", "South London", "slp-retrofit"),
    ("SW19", "South London", "slp-retrofit"),
    ("SM1", "South London", "slp-retrofit"),
]

UK_PATH = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "uk-path.txt")).read()

# Map dots: (label, anchor or None, x, y, label x, label y, text anchor)
MAP_DOTS = [
    ("Tamworth", "tamworth", 195.7, 340.2, 210, 344, "start"),
    ("South London", "south-london", 241.8, 401.3, 300, 396, "start"),
    ("East Sussex", "east-sussex", 247.3, 431.9, 300, 456, "start"),
    ("Torbay", "torbay", 140.0, 453.5, 154, 474, "start"),
]


def map_dot(i, label, anchor, x, y, lx, ly, ta):
    leader = ""
    if abs(lx - x) > 30:
        leader = f'<path class="leader" d="M{x} {y} L{lx - 6} {ly - 4}"/>'
    inner = (f'{leader}<circle class="pulse" cx="{x}" cy="{y}" r="6"/>'
             f'<circle class="dot" cx="{x}" cy="{y}" r="6"/>'
             f'<text x="{lx}" y="{ly}" text-anchor="{ta}">{label}</text>')
    if anchor:
        return f'<a class="map-dot" data-i="{i}" href="#{anchor}" aria-label="{label}: see the case study">{inner}</a>'
    return f'<g class="map-dot is-plain" data-i="{i}">{inner}</g>'


UK_MAP = (f'<svg class="uk-map" viewBox="-6 0 420 482" role="img" aria-label="Map of the UK showing where we have worked">'
          f'<path class="uk" d="{UK_PATH}"/>'
          + "".join(map_dot(i, *d) for i, d in enumerate(MAP_DOTS)) + '</svg>')

VENN = """<svg class="venn" viewBox="0 0 400 380" role="img" aria-label="Business support, skills and community engagement overlap in your area">
          <circle class="c c1" data-s="1" cx="140" cy="140" r="112"/>
          <circle class="c c2" data-s="2" cx="260" cy="140" r="112"/>
          <circle class="c c3" data-s="3" cx="200" cy="244" r="112"/>
          <text class="n n1" x="98" y="118">01</text>
          <text class="n n2" x="302" y="118">02</text>
          <text class="n n3" x="200" y="318">03</text>
          <text class="mid" x="200" y="184">Your area</text>
        </svg>"""

p = [head("Place-based growth | Studio Zao",
          "We help councils and strategic authorities design and launch business support, skills and community programmes, on the ground and accelerated by AI.", ""),
     header("")]

tiles = "".join(f'<li class="tile t{i}"><a href="#{a}" aria-label="{c}, {n}: see our work">'
                f'<span class="code">{c}</span><span class="pl">{n}</span></a></li>'
                for i, (c, n, a) in enumerate(POSTCODES))

p.append(f"""<main id="main">
<section class="hero">
  <div class="wrap">
    <p class="eyebrow-line">A Studio Zao service</p>
    <p class="hero-title">Place-based growth</p>
    <div class="hero-body">
      <div class="hero-copy">
        <h1 class="hero-sub">What could growth look like <span class="accent">in your area?</span></h1>
        <p class="lede">We help councils and strategic authorities turn local growth plans into programmes that people use. We design business support, skills and community engagement together, because residents experience them as one place. Our team works on the ground, from first brief to launch, and uses AI to move faster. You set the ambition for your area. We'll launch it for you.</p>
        <p class="tagline">Prosperity in every postcode.</p>
        <a class="connect-chip" href="#connects" data-end="{NEXT_CONNECT['end']}"><span class="live" aria-hidden="true"></span>Connects<span class="chip-next"> · {NEXT_CONNECT['chip']}</span><span class="chip-arrow" aria-hidden="true">↓</span></a>
        <div class="actions">
          <a class="btn" href="{CHRIS_CALENDLY_URL}"{ext_attrs(CHRIS_CALENDLY_URL)}>Book a 30-minute call</a>
          <a class="btn btn-ghost" href="{EVENT_URL}"{ext_attrs(EVENT_URL)}>Join us on 15 December</a>
        </div>
      </div>
      <ul class="tiles" aria-label="Postcodes where we have delivered work">{tiles}</ul>
    </div>
  </div>
</section>

<section class="section tint" id="who">
  <div class="wrap split">
    <div class="who-side">
      <h2 class="eyebrow reveal">Who we are</h2>
      <div class="map-wrap reveal">{UK_MAP}</div>
    </div>
    <div class="reveal">
      <p class="big">Studio Zao is an entrepreneurial, delivery-led London studio. We propose what others don't, then we deliver it. We take ideas from first brief to launch, and we stay on the ground until they work. Councils and partners, including the South London Partnership and the Mayor of London, work with us to design and run programmes with local businesses and residents.</p>
      <p class="who-line">Place-based growth starts with the place: its businesses, its residents and what they need next.</p>
      <div class="work-in">
        <p class="work-in-label">See our work:</p>
        <ul class="places">{''.join(place_item(n, a) for n, a in PLACES)}</ul>
      </div>
    </div>
  </div>
</section>

<section class="section" id="how">
  <div class="wrap">
    <p class="label reveal">How we work</p>
    <h2 class="reveal">Residents see one place. So do we.</h2>
    <p class="section-intro reveal">Councils often fund business support, skills and community engagement separately. Residents experience them as one place, so we design each strand to strengthen the others.</p>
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
    <h2 class="reveal">What we've launched in places like yours</h2>
    <p class="section-intro reveal">Business support, skills and community engagement work best together. Here is some of what we have delivered across the UK.</p>
    <div class="filters reveal" role="group" aria-label="Filter case studies">
      <button type="button" class="filter is-on" data-filter="all" aria-pressed="true">All</button>
      <button type="button" class="filter" data-filter="Business support" aria-pressed="false">Business support</button>
      <button type="button" class="filter" data-filter="Skills and employment" aria-pressed="false">Skills and employment</button>
      <button type="button" class="filter" data-filter="Community engagement and co-design" aria-pressed="false">Community engagement and co-design</button>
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
      <article class="ticket reveal" data-start="{NEXT_CONNECT['start']}" data-end="{NEXT_CONNECT['end']}">
        <div class="stub">
          <span class="wd">{NEXT_CONNECT['weekday']}</span>
          <span class="dd">{NEXT_CONNECT['day']}</span>
          <span class="mm">{NEXT_CONNECT['month']}</span>
        </div>
        <div class="tbody">
          <p class="countdown" hidden><span class="live" aria-hidden="true"></span><span class="cd-text"></span></p>
          <h3>{html.escape(NEXT_CONNECT['title'])}</h3>
          <p class="when">{html.escape(NEXT_CONNECT['when'])}</p>
          <p>{html.escape(NEXT_CONNECT['blurb'])}</p>
          <a class="btn" href="{NEXT_CONNECT['url']}" target="_blank" rel="noopener noreferrer">Register <span class="nudge" aria-hidden="true">→</span></a>
        </div>
      </article>
      <article class="ticket ticket-soon reveal">
        <div class="stub">
          <span class="wd">2027</span>
          <span class="dd">Jan</span>
          <span class="mm">to Mar</span>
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
      <a class="btn btn-light" href="{CHRIS_CALENDLY_URL}"{ext_attrs(CHRIS_CALENDLY_URL)}>Book a 30-minute call</a>
      <a class="btn btn-ghost-light" href="{CONNECT_INVITE}">Ask for a Connect invite</a>
    </div>
  </div>
</section>
</main>
""")
p.append(footer())
open(os.path.join(OUT, "index.html"), "w").write("".join(p))

open(os.path.join(OUT, ".nojekyll"), "w").write("")
print("built")
