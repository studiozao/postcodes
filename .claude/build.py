"""Generates the Local economic prosperity microsite as static HTML.
Placeholders in [square brackets] are kept verbatim and highlighted."""
import html, re, os, sys

OUT = sys.argv[1]
from urllib.parse import quote as _q
BOOK = "mailto:chris@studiozao.com?subject=" + _q("Local economic prosperity: 30-minute conversation")
CONNECT = "mailto:marketing@studiozao.com?subject=" + _q("Next Connect")
EMAIL = "marketing@studiozao.com"

# ---- BANNER: the one place to change the top-of-page banner ----
# After 15 December, swap these for the next Connect. Set BANNER_TEXT to ""
# to hide the banner on every page.
BANNER_TEXT = "Join us on 15 December for IMPACT Tamworth: reflections on place-based growth."
BANNER_LINK_TEXT = "Register →"
BANNER_URL = "https://calendly.com/studio_zao/place-based-growth-impact-tamworth-reflections"

# ---- HERO LINKS ----
# Chris's 30-minute Calendly. "#" until he sets it up.
CHRIS_CALENDLY_URL = "#"
EVENT_URL = BANNER_URL


def ext_attrs(url):
    """Open real links in a new tab; leave the '#' placeholder alone."""
    return '' if url == "#" else ' target="_blank" rel="noopener noreferrer"'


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


def banner():
    if not BANNER_TEXT:
        return ""
    return f"""<div class="banner">
  <p>{html.escape(BANNER_TEXT)} <a href="{BANNER_URL}"{ext_attrs(BANNER_URL)}>{html.escape(BANNER_LINK_TEXT)}</a></p>
</div>
"""


def header(root):
    return banner() + f"""<header class="site-header">
  <div class="wrap bar">
    <div class="brand-group">
      <a class="brand" href="https://studiozao.com" aria-label="Studio Zao home"><img src="{root}assets/studiozao-logo.png" alt="Studio Zao" width="113" height="35"></a>
      <span class="brand-label">A Studio Zao service · Place-based growth</span>
    </div>
    <nav aria-label="Main">
      <a href="{root}index.html#how">How we work</a>
      <a href="{root}index.html#what">What we do</a>
      <a href="{root}index.html#value">Social value</a>
      <a class="btn btn-small" href="{root}index.html#contact">Get in touch</a>
    </nav>
  </div>
</header>
"""


def footer():
    return f"""<footer class="site-footer">
  <div class="wrap foot">
    <p><strong>Studio Zao</strong>, London</p>
    <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p><a href="https://studiozao.com">studiozao.com</a></p>
    <p>Looking for Next Steps Studios? Visit <a href="https://nss.studiozao.com">nss.studiozao.com</a></p>
  </div>
</footer>
<script>
(function(){{
  if(!('IntersectionObserver' in window))return;
  var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target);}}}})}},{{rootMargin:'0px 0px -8% 0px'}});
  document.querySelectorAll('.reveal').forEach(function(el){{io.observe(el)}});
}})();
</script>
</body>
</html>
"""


STRANDS = [
    {"id": "business", "name": "Business support",
     "intro": "Programmes that help local businesses start, grow and adopt new tools, including practical AI. Support can be built around a sector or a local cluster of businesses."},
    {"id": "skills", "name": "Employment, skills and jobs",
     "intro": "Programmes that build entrepreneurial skills and connect people to employers and real work."},
    {"id": "community", "name": "Community engagement and co-design",
     "intro": "Engagement that brings residents into the design of services, places and plans, and leaves something behind."},
]

# ---- OUR WORK: the six case study cards, in page order ----
# Anything in [square brackets] is a placeholder and is highlighted on the page.
# Set "hidden": True to switch a card off without deleting it.
WORK = [
    {"id": "torbay", "tag": "Business support", "place": "Torbay", "title": "Impact Torbay",
     "challenge": "[one line on the challenge for Torbay's businesses]",
     "did": "[what the programme delivered]",
     "outcome": "[outcome, with a figure if confirmed]",
     "quote": "[quote from Gemma, pending consent]"},
    {"id": "tamworth", "tag": "Business support", "place": "Tamworth", "title": "Impact Tamworth",
     "challenge": "[one line on the challenge]",
     "did": "[what the programme delivered]",
     "outcome": "[outcome, with a figure if confirmed]",
     "quote": "[quote, pending consent]"},
    {"id": "south-london", "tag": "Skills and employment", "place": "South London", "title": "Next Steps Studios",
     "challenge": "Many recent graduates in South London were unsure what to do next.",
     "did": "A free, three week, in-person programme at Clapham Junction in summer 2026. Teams built and tested ideas on real briefs from Peabody, Unilever and EY Foundation, used AI throughout, and pitched at a live showcase.",
     "outcome": "[outcome, with a figure if confirmed]",
     "supported": "the South London Partnership and the Mayor of London",
     "link": ("See the programme →", "https://nss.studiozao.com")},
    {"id": "tower-hamlets", "tag": "[Skills and employment, confirm with Sara]", "place": "Tower Hamlets",
     "title": "[programme name]",
     "challenge": "[one line on the challenge]",
     "did": "[what the programme delivered]",
     "outcome": "[outcome, with a figure if confirmed]",
     "hidden": True},  # hidden until Sara's content is in
    {"id": "slp-retrofit", "tag": "Community engagement", "place": "South London",
     "title": "Green retrofit roadmap, South London Partnership",
     "challenge": "[one line on the retrofit challenge, confirm scope]",
     "did": "We brought partners together through a roundtable and a hack on green retrofit, then turned what we heard into a roadmap report.",
     "outcome": "[outcome, confirm]",
     "link": ("[link to the report, if public]", None)},
    {"id": "community-led", "tag": "Community engagement", "place": "Torbay",
     "title": "[Community hacks, Torbay, confirm name]",
     "challenge": "[one line on the challenge]",
     "did": "We ran community hacks, including a stand-up paddleboarding hack and a creative hack, with residents and local businesses. [confirm details]",
     "outcome": "The hacks led to community-led projects. [confirm and add specifics]",
     "quote": "[quote, pending consent]"},
]


def work_card(c):
    hidden = ' data-hidden="true"' if c.get("hidden") else ""
    extra = ""
    if c.get("supported"):
        extra += f'\n    <p class="supported"><span>Supported by</span> {t(c["supported"])}</p>'
    if c.get("quote"):
        extra += f'\n    <blockquote class="proof">{t(c["quote"])}</blockquote>'
    if c.get("link"):
        label, href = c["link"]
        if href:
            extra += f'\n    <a class="ext" href="{href}" target="_blank" rel="noopener noreferrer">{t(label)}</a>'
        else:
            extra += f'\n    <p class="ext">{t(label)}</p>'
    return f"""<article class="work-card reveal" id="{c['id']}"{hidden}>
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


HOW = [
    ("Business-led", "We start from what local businesses and residents need, then design the programme around them."),
    ("Local and in person", "Our team is on the ground in the places we work, running sessions and mentoring people directly."),
    ("Co-designed", "Residents, businesses and partners shape the programme with us from the start."),
    ("Adaptable", "We test, learn and adjust while a programme runs."),
    ("AI to make things happen", "We use AI in our own delivery, and help businesses and teams put it to practical use."),
    ("Accessible", "We design for people who don't usually take part."),
]

# "See our work in" strip. Anchor None = plain text (no case study content yet).
PLACES = [
    ("Torbay", "torbay"),
    ("Tamworth", "tamworth"),
    ("Tower Hamlets", None),
    ("South London", "south-london"),
]


def place_item(name, anchor):
    if anchor:
        return f'<li><a href="#{anchor}">{name}</a></li>'
    return ('<li><!-- TODO: make this a link to #tower-hamlets once the case study is filled in -->'
            f'<span>{name}</span></li>')

# ---------- index ----------
p = [head("Place-based growth | Studio Zao",
          "We help councils and strategic authorities design and launch business support, skills and community programmes, on the ground and accelerated by AI.", ""),
     header("")]

p.append(f"""<main id="main">
<section class="hero">
  <div class="wrap">
    <p class="eyebrow-line">A Studio Zao service</p>
    <p class="hero-title">Place-based growth</p>
    <h1 class="hero-sub">What could growth look like <span class="accent">in your area?</span></h1>
    <p class="lede">We help councils and strategic authorities turn local growth plans into programmes that people use. We design business support, skills and community engagement together, because residents experience them as one place. Our team works on the ground, from first brief to launch, and uses AI to move faster. You set the ambition for your area. We'll launch it for you.</p>
    <p class="tagline">Place-Based Growth: Prosperity in Every Postcode</p>
    <div class="actions">
      <a class="btn" href="{CHRIS_CALENDLY_URL}"{ext_attrs(CHRIS_CALENDLY_URL)}>Book a 30-minute call</a>
      <a class="btn btn-ghost" href="{EVENT_URL}"{ext_attrs(EVENT_URL)}>Join us on 15 December</a>
    </div>
  </div>
</section>

<section class="section" id="who">
  <div class="wrap split">
    <h2 class="eyebrow reveal">Who we are</h2>
    <div class="reveal">
      <p class="big">Studio Zao is an entrepreneurial, delivery-led London studio. We propose what others don't, then we deliver it. We take ideas from first brief to launch, and we stay on the ground until they work. Councils and partners, including the South London Partnership and the Mayor of London, work with us to design and run programmes with local businesses and residents.</p>
      <div class="work-in">
        <p class="work-in-label">See our work in:</p>
        <ul class="places">{''.join(place_item(n, a) for n, a in PLACES)}</ul>
      </div>
    </div>
  </div>
</section>

<section class="section tint" id="how">
  <div class="wrap">
    <h2 class="reveal">How we work</h2>
    <ol class="how">
      {''.join(f'<li class="reveal"><h3>{t(a)}</h3><p>{t(b)}</p></li>' for a, b in HOW)}
    </ol>
  </div>
</section>

<section class="section" id="why">
  <div class="wrap split">
    <h2 class="reveal">Why the three strands belong together</h2>
    <div class="reveal">
      <p class="big">Councils often fund business support, skills and community engagement from separate budgets and teams. Residents and businesses experience them as one place.</p>
      <ul class="links">
        <li><span class="from">Skills</span><span class="arrow" aria-hidden="true">&rarr;</span><span>A skills programme can produce new founders.</span></li>
        <li><span class="from">Community</span><span class="arrow" aria-hidden="true">&rarr;</span><span>Community engagement shows which support people will actually use.</span></li>
        <li><span class="from">Business</span><span class="arrow" aria-hidden="true">&rarr;</span><span>Business support creates the jobs that skills programmes prepare people for.</span></li>
      </ul>
      <p>We work across all three, so whichever strand you start with, we design it to connect to the others.</p>
    </div>
  </div>
</section>

<section class="section tint" id="what">
  <div class="wrap">
    <h2 class="reveal">What we do</h2>
    <p class="section-intro reveal">What could growth look like in your area?</p>
""")
VENN = """<svg class="venn" viewBox="0 0 400 380" role="img" aria-label="Business support, skills and community engagement overlap in your area">
          <circle class="c c1" cx="140" cy="140" r="112"/>
          <circle class="c c2" cx="260" cy="140" r="112"/>
          <circle class="c c3" cx="200" cy="244" r="112"/>
          <text class="n n1" x="98" y="118">01</text>
          <text class="n n2" x="302" y="118">02</text>
          <text class="n n3" x="200" y="318">03</text>
          <text class="mid" x="200" y="184">Your area</text>
        </svg>"""
p.append(f"""    <div class="offer">
      <div class="venn-wrap reveal">
        {VENN}
      </div>
      <ol class="strand-list">
""")
for i, s in enumerate(STRANDS, 1):
    p.append(f"""        <li class="strand-item s{i} reveal" id="{s['id']}">
          <span class="dot" aria-hidden="true">0{i}</span>
          <div>
            <h3>{t(s['name']).replace('co-design', '<span class="nowrap">co-design</span>')}</h3>
            <p>{t(s['intro'])}</p>
          </div>
        </li>
""")
p.append("""      </ol>
""")
p.append(f"""    </div>
  </div>
</section>

<!-- DRAFT: placeholders must be filled or the card hidden before launch -->
<section class="section work" id="work">
  <div class="wrap">
    <p class="label reveal"><span class="label-num">04</span> Our work</p>
    <h2 class="reveal">What we've launched in places like yours</h2>
    <p class="section-intro reveal">Business support, skills and community engagement work best together. Here is some of what we have delivered across the UK.</p>
    <div class="work-grid">
  {"".join(work_card(c) for c in WORK)}
    </div>
  </div>
</section>

<section class="section" id="value">
  <div class="wrap split">
    <h2 class="reveal">What our work leaves behind</h2>
    <div class="reveal">
      <p class="big">Our programmes leave more in a place than the contract asks for: community-led projects, new local networks, and people taking part who usually don't.</p>
      <p>{t('[One or two examples from Torbay or Tamworth, with a figure if we have one.]')}</p>
    </div>
  </div>
</section>

<section class="cta" id="contact">
  <div class="wrap">
    <h2>Let's talk about your area</h2>
    <p class="lede">Tell us what you want to change locally. We will tell you honestly whether we can help, and what has worked elsewhere.</p>
    <div class="actions">
      <a class="btn btn-light" href="{BOOK}">Book a 30-minute conversation</a>
      <a class="btn btn-ghost-light" href="{CONNECT}">Ask about our next Connect</a>
    </div>
    <p class="small">Connects are small, invite-only roundtables for council and partnership leads, each on one topic.</p>
  </div>
</section>
</main>
""")
p.append(footer())
open(os.path.join(OUT, "index.html"), "w").write("".join(p))

open(os.path.join(OUT, ".nojekyll"), "w").write("")
print("built")
