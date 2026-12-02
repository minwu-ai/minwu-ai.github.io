"""
build_site.py — turns markdown in posts/ (and pages/) into a finished website in public/

Run it with:  python build_site.py

Articles live in posts/published/ and posts/unpublished/ as markdown files
(the folders are a convenience view — the `published:` flag is what decides
what ships; run organize_posts.py to re-file after flipping it); standalone pages (e.g. About) live in
pages/. This reads them, wraps them in templates/base.html, and writes ready-to-serve
HTML into public/. Posts with "published: false" are skipped (the review gate).
"""

import os
import re
import html
import shutil
import struct
import datetime
from pathlib import Path

import markdown
import frontmatter
from jinja2 import Template

# ----------------------------------------------------------------------
# EDIT THESE — your site's basic info
# ----------------------------------------------------------------------
SITE_NAME = "Min Wu"
SITE_NAME_HTML = 'Min<span> Wu</span>'   # the <span> part shows in the accent color
AUTHOR = "Min Wu"
SITE_DESCRIPTION = ("Analysis of frontier AI safety, evaluation, and governance \u2014 with occasional notes on history, people, and life outside the work.")
SITE_URL = "https://minwu-ai.github.io"

# Small kicker shown above your name on the home page (was a duplicate "Min Wu").
HOME_EYEBROW = "Home"
# Epigraph under the home lede: (quote, attribution). Set HOME_QUOTE = None to hide.
HOME_QUOTE = (
    "Uncertainty is the only certainty there is, and knowing how to live with "
    "insecurity is the only security.",
    "John Allen Paulos",
)

# Contact / social links shown in the footer (all pages) and the home hero.
SOCIAL_LINKS = {
    "LinkedIn": "https://www.linkedin.com/in/wumin2021/",
    "GitHub": "https://github.com/minw0607",
    "Email": "mailto:min.wu.2020@gmail.com",
}

# Curated topics shown on the Topics page (in this order), even when empty.
# A post joins a topic when its `tag` matches the topic name. Edit freely.
TOPICS = [
    ("AI Governance", "Frameworks, model risk, and accountability for AI systems."),
    ("AI Safety", "Keeping increasingly capable systems controllable and secure."),
    ("Alignment", "Making AI systems pursue what we actually intend."),
    ("Evaluation", "Measuring capability, safety, and reliability of models."),
    ("Agentic AI", "Systems that take actions, not just generate text."),
    ("Regulation & Policy", "Laws, standards, and the politics shaping AI."),
    ("Industry", "Model releases, labs, and the business of AI."),
    ("History & People", "Events, stories, and figures from the past — and what they "
                         "still explain about the present."),
    ("Western Legal Tradition", "The principles, traditions, and historical turning "
                                "points behind Western and U.S. law."),
    ("Life", "Notes and photos from outside the work."),
]

# Four doors onto the site, shown on the home page and used to cluster the
# Topics page. This is a navigation layer over TOPICS above — posts are not
# retagged and existing /topics/<slug>/ URLs are untouched. A post may sit
# behind two doors, which is fine: these are entry points, not a filing system.
# `slug` is the page created under /topics/; where a group is a single topic it
# reuses that topic's own page instead of creating a duplicate.
TOPIC_GROUPS = [
    ("AI Safety & Alignment", "ai-safety-alignment",
     "Whether these systems behave \u2014 and how we would know.",
     ["AI Safety", "Alignment", "Evaluation"]),
    ("AI Governance & Policy", "ai-governance-policy",
     "Who is accountable, and the rules taking shape around them.",
     ["AI Governance", "Regulation & Policy", "Industry"]),
    ("Agentic AI", "agentic-ai",
     "Systems that take actions, not just generate text \u2014 where safety, "
     "evaluation, and governance meet in practice.",
     ["Agentic AI"]),
    ("Beyond AI", "beyond-ai",
     "History, people, travel, and the things worth thinking about anyway.",
     ["History & People", "Western Legal Tradition", "Life"]),
]

# Projects shown on the Projects page. Each links to its repo. Edit freely.
# (name, short description, repo URL). The shared avatar is assets/axiom-avatar.svg.
PROJECT_AVATAR = "/assets/axiom-avatar.svg"
PROJECTS = [
    ("Axiom Agent Platform",
     "A governed multi-agent platform for commercial lending — specialist agents "
     "draft a cited credit memo behind a versioned API, with layered guardrails, "
     "deterministic calculations, a human approval gate, and an append-only "
     "evidence bundle for every job.",
     "https://github.com/minw0607/axiom_agent_platform"),
    ("AI Governance & Assurance Library",
     "A versioned library of governance and assurance artifacts — frameworks, "
     "assessments, testing procedures, checklists, and evidence templates — organized "
     "by purpose and mapped across NIST AI RMF, the EU AI Act, OWASP, and SR 26-2, "
     "with an overlay for agentic AI.",
     "https://github.com/minw0607/ai-governance-assurance"),
    ("GenAI Alignment",
     "A scenario library and testing framework for GenAI alignment — objective drift, "
     "robustness, and agentic/enterprise risk — tested against Azure OpenAI and Claude, "
     "with audit-ready findings mapped to governance frameworks.",
     "https://github.com/minw0607/genai_alignment"),
    ("Regulus",
     "AI governance standards lookup powered by RAG and knowledge graphs — retrieves "
     "applicable risks and cross-referenced guidance across NIST AI RMF, SR 26-2, the "
     "EU AI Act, and more.",
     "https://github.com/minw0607/Regulus"),
    ("LLM Red Teaming",
     "A modular toolkit for red teaming LLMs — adversarial attacks, jailbreak "
     "evaluation (JailbreakBench), and prompt injection, with pluggable targets and "
     "automated judges. Built for AI safety practitioners.",
     "https://github.com/minw0607/llm_red_teaming"),
    ("GenAI Capability Bench",
     "A modular benchmark suite evaluating GenAI across accuracy, truthfulness, "
     "instruction following, reasoning, RAG, tool use, and agentic task completion.",
     "https://github.com/minw0607/genai_capability_bench"),
    ("Multi-Agent OTel Eval",
     "Enterprise-grade GenAI observability and evaluation using OpenTelemetry "
     "conventions, with multi-agent orchestration tested on the Mind2Web benchmark.",
     "https://github.com/minw0607/multi_agent_otel_eval"),
    ("RAG Eval Framework",
     "Provider-agnostic RAG evaluation benchmarked on HotpotQA — 13 metrics, "
     "multi-prompt comparison, failure diagnosis, and an auto-generated audit report.",
     "https://github.com/minw0607/rag_eval_framework"),
    ("Geometric Knowledge Network",
     "A lightweight geometric knowledge network that augments vector RAG with "
     "document-grounded graph structure, hybrid retrieval, and evaluation.",
     "https://github.com/minw0607/geometric_knowledge_network"),
    ("ML Validation Framework",
     "Interactive ML model validation — explainability, weak spots, robustness, and "
     "fairness — widget-driven, no-code demo.",
     "https://github.com/minw0607/ml_validation_framework"),
]
# ----------------------------------------------------------------------

ROOT = Path(__file__).parent
POSTS_DIR = ROOT / "posts"
PAGES_DIR = ROOT / "pages"
ASSETS_DIR = ROOT / "assets"
PUBLIC_DIR = ROOT / "public"
TEMPLATE = Template((ROOT / "templates" / "base.html").read_text())

md = markdown.Markdown(extensions=["extra", "smarty", "sane_lists"])


def render_page(page_title, page_description, inner_html,
                nav_active="", canonical_path="/", og_type="website", wide=False,
                footer_disclaimer=True):
    return TEMPLATE.render(
        page_title=page_title,
        page_description=page_description,
        site_name=SITE_NAME,
        site_name_html=SITE_NAME_HTML,
        site_url=SITE_URL,
        author=AUTHOR,
        year=datetime.date.today().year,
        content=inner_html,
        nav_active=nav_active,
        canonical_path=canonical_path,
        og_type=og_type,
        wide=wide,
        footer_disclaimer=footer_disclaimer,
        social_html=social_links_html(),
        needs_mermaid=('class="mermaid"' in inner_html),
        needs_math=has_math(inner_html),
    )


# Social / contact icons (inline SVG, fill=currentColor).
_SOCIAL_ICONS = {
    "LinkedIn": '<path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 0 1-2.063-2.065 2.064 2.064 0 1 1 2.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>',
    "GitHub": '<path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23A11.509 11.509 0 0 1 12 5.803c1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222 0 1.606-.014 2.898-.014 3.293 0 .322.216.694.825.576C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/>',
    "Email": '<path d="M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/>',
}


def social_links_html(extra_class=""):
    cls = ("social-row " + extra_class).strip()
    items = []
    for name, url in SOCIAL_LINKS.items():
        ext = "" if url.startswith("mailto:") else ' target="_blank" rel="noopener"'
        items.append(
            '<a href="{url}"{ext} aria-label="{name}" title="{name}">'
            '<svg viewBox="0 0 24 24" aria-hidden="true">{icon}</svg></a>'.format(
                url=url, ext=ext, name=name, icon=_SOCIAL_ICONS[name]))
    return '<div class="{cls}">{items}</div>'.format(cls=cls, items="".join(items))


# Home hero animation: a drifting "neural constellation" — nodes wander with random
# jitter (never settling), thin links fade as they drift apart. Abstract nod to AI +
# the uncertainty quote. Dependency-free canvas; respects prefers-reduced-motion.
HERO_ANIM = """<canvas class="hero-anim" id="heroAnim" aria-hidden="true"></canvas>
<script>
(function(){
  var c=document.getElementById('heroAnim'); if(!c) return;
  var ctx=c.getContext('2d'), DPR=Math.max(1,window.devicePixelRatio||1), S=300, N=18, LINK=94;
  function accent(){var v=getComputedStyle(document.documentElement).getPropertyValue('--accent').trim();return v||'#2f5d50';}
  function rgb(h){h=h.replace('#','');if(h.length===3)h=h.replace(/(.)/g,'$1$1');var n=parseInt(h,16);return [(n>>16)&255,(n>>8)&255,n&255];}
  c.width=S*DPR; c.height=S*DPR; c.style.width=S+'px'; c.style.height=S+'px'; ctx.setTransform(DPR,0,0,DPR,0,0);
  var p=[],i,j; for(i=0;i<N;i++)p.push({x:Math.random()*S,y:Math.random()*S,vx:(Math.random()-0.5)*0.35,vy:(Math.random()-0.5)*0.35});
  var col=rgb(accent()), f=0;
  function draw(){
    if(f%150===0)col=rgb(accent());
    ctx.clearRect(0,0,S,S);
    for(i=0;i<N;i++){var a=p[i];
      a.vx+=(Math.random()-0.5)*0.05; a.vy+=(Math.random()-0.5)*0.05;
      a.vx=Math.max(-0.6,Math.min(0.6,a.vx)); a.vy=Math.max(-0.6,Math.min(0.6,a.vy));
      a.x+=a.vx; a.y+=a.vy;
      if(a.x<2||a.x>S-2)a.vx*=-1; if(a.y<2||a.y>S-2)a.vy*=-1;
      a.x=Math.max(2,Math.min(S-2,a.x)); a.y=Math.max(2,Math.min(S-2,a.y));
    }
    for(i=0;i<N;i++)for(j=i+1;j<N;j++){var dx=p[i].x-p[j].x,dy=p[i].y-p[j].y,d=Math.sqrt(dx*dx+dy*dy);
      if(d<LINK){ctx.strokeStyle='rgba('+col[0]+','+col[1]+','+col[2]+','+(1-d/LINK)*0.4+')';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(p[i].x,p[i].y);ctx.lineTo(p[j].x,p[j].y);ctx.stroke();}}
    for(i=0;i<N;i++){ctx.fillStyle='rgba('+col[0]+','+col[1]+','+col[2]+',0.75)';ctx.beginPath();ctx.arc(p[i].x,p[i].y,2,0,6.2832);ctx.fill();}
    f++;
  }
  if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches){draw();return;}
  (function loop(){draw();requestAnimationFrame(loop);})();
})();
</script>"""


# Small "copy link / share" control (wired up by JS in the template).
SHARE_ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
              'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
              '<path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"/>'
              '<polyline points="16 6 12 2 8 6"/><line x1="12" y1="2" x2="12" y2="15"/></svg>')


def share_button(url, label="Copy link", icon_only=False):
    cls = "share-btn icon-only" if icon_only else "share-btn"
    text = "" if icon_only else '<span>{}</span>'.format(label)
    aria = "Share or copy link"
    return ('<button class="{cls}" type="button" data-share-url="{url}" '
            'aria-label="{aria}" title="{aria}">{icon}{text}</button>').format(
                cls=cls, url=url, aria=aria, icon=SHARE_ICON, text=text)


def slugify(value):
    return re.sub(r"[^a-z0-9]+", "-", str(value).lower()).strip("-")


_TOPIC_BY_LOWER = {name.lower(): name for name, _ in TOPICS}


HOME_POSTS = 10        # how many recent posts the homepage shows; rest go to /archive/

UNKNOWN_TAGS = set()   # populated during the build; reported at the end


def normalize_tags(raw):
    """A post's `tag` may be one value, a comma-separated string, or a YAML list.
    Return a de-duped list of tag names (mapped to the curated topic casing)."""
    if not raw:
        return []
    values = raw if isinstance(raw, list) else str(raw).split(",")
    out = []
    for v in values:
        v = str(v).strip()
        if not v:
            continue
        canon = _TOPIC_BY_LOWER.get(v.lower(), v)
        # A tag that isn't a curated topic still renders a pill, but links to a
        # /topics/ page that is never generated — a silent 404. Warn loudly so a
        # typo like "AI Evaluation" is caught at build time, not months later.
        if canon not in _TOPIC_BY_LOWER.values():
            UNKNOWN_TAGS.add(canon)
        if canon not in out:
            out.append(canon)
    return out


def tag_pills(tags):
    return "".join(
        '<a class="tag" href="/topics/{ts}/">{t}</a>'.format(ts=slugify(t), t=t)
        for t in tags)


# ---- Markdown rendering with Mermaid + LaTeX math support ---------------
_MERMAID_RE = re.compile(r"```mermaid\s*\n(.*?)```", re.DOTALL)

# Math spans, using MathJax 3's default delimiters. Bare $...$ is deliberately
# NOT matched: it collides with ordinary dollar amounts in the prose.
# These must be hidden from Markdown before conversion, because Markdown treats
# "\(" as an escaped parenthesis and silently eats the backslash, and smarty
# rewrites quotes and dashes inside formulas.
_MATH_RE = re.compile(r"\$\$.+?\$\$|\\\[.+?\\\]|\\\(.+?\\\)", re.DOTALL)


def has_math(text):
    return bool(_MATH_RE.search(text))


def render_markdown(text):
    """Convert markdown to HTML, turning ```mermaid blocks into <pre class="mermaid">
    elements (rendered client-side by mermaid.js) and passing LaTeX math through
    untouched for MathJax to typeset."""
    blocks = []
    formulas = []

    def stash(m):
        blocks.append(m.group(1).strip())
        return "\n\nMERMAIDBLOCK{}END\n\n".format(len(blocks) - 1)

    def stash_math(m):
        formulas.append(m.group(0))
        return "MATHSPAN{}END".format(len(formulas) - 1)

    text = _MATH_RE.sub(stash_math, _MERMAID_RE.sub(stash, text))

    md.reset()
    out = md.convert(text)
    for i, diagram in enumerate(blocks):
        token = "MERMAIDBLOCK{}END".format(i)
        pre = '<pre class="mermaid">{}</pre>'.format(html.escape(diagram))
        out = out.replace("<p>{}</p>".format(token), pre).replace(token, pre)
    for i, formula in enumerate(formulas):
        out = out.replace("MATHSPAN{}END".format(i), formula)
    return out


def image_dimensions(path):
    """(width, height) read from a PNG/JPEG file's own header, or None if it
    can't be determined. No image library needed -- just the file's magic
    bytes -- so this costs nothing to run on every build."""
    try:
        with open(path, "rb") as f:
            head = f.read(32)
            if head[:8] == b"\x89PNG\r\n\x1a\n":
                w, h = struct.unpack(">II", head[16:24])
                return w, h
            if head[:2] == b"\xff\xd8":
                f.seek(2)
                while True:
                    marker = f.read(2)
                    if len(marker) < 2 or marker[0] != 0xFF:
                        return None
                    if marker[1] in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                                      0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                        f.read(3)
                        h, w = struct.unpack(">HH", f.read(4))
                        return w, h
                    seg_len = struct.unpack(">H", f.read(2))[0]
                    f.seek(seg_len - 2, 1)
    except (OSError, struct.error):
        pass
    return None


# A cover this wide relative to its height is almost certainly an editorial
# banner with text baked in (this site's generated covers run ~1672x941,
# ratio ~1.78) rather than a photo -- cropping it to the 3:2 default would
# cut off the title. Real camera photos used as covers run ~1.33 (4:3) or
# narrower, well under this line.
BANNER_ASPECT_RATIO = 1.6


def load_posts():
    posts = []
    for path in sorted(POSTS_DIR.rglob("*.md")):   # rglob: posts/ or posts/<state>/
        if path.parent.name == "archive":         # superseded drafts never ship
            continue
        post = frontmatter.load(path)
        # Review gate: posts with "published: false" are hidden until you approve.
        # (Posts with no "published" field are treated as published.)
        if post.get("published", True) is False:
            continue
        title = post.get("title", path.stem)
        date_str = str(post.get("date", datetime.date.today().isoformat()))[:10]
        try:
            date = datetime.date.fromisoformat(date_str)
        except ValueError:
            date = datetime.date.today()
        slug = post.get("slug", path.stem)
        excerpt = post.get("excerpt", "")
        tags = normalize_tags(post.get("tag", ""))
        takeaway = post.get("takeaway", "")
        cover = str(post.get("cover", "")).strip()
        # Ignore unfilled placeholders (e.g. "/assets/" with no filename) so a blank
        # cover never renders a broken image.
        if cover in ("/assets/", "/assets") or cover.endswith("/"):
            cover = ""
        cover_alt = str(post.get("cover_alt", "")).strip()
        # "Illustration:" alone (the placeholder prefix) isn't a real caption
        if cover_alt.rstrip(": ").strip().lower() in ("illustration", ""):
            cover_alt = ""
        cover_fit = str(post.get("cover_fit", "")).strip()
        # Auto-detect banner-style covers so cropping them to 3:2 never cuts
        # off baked-in text -- only when the post hasn't set cover_fit itself.
        if cover and not cover_fit:
            dims = image_dimensions(ASSETS_DIR / Path(cover).name)
            if dims and dims[1] and dims[0] / dims[1] >= BANNER_ASPECT_RATIO:
                cover_fit = "full"
        body_html = render_markdown(post.content)
        posts.append({
            "title": title, "date": date, "date_str": date.strftime("%b %d, %Y"),
            "slug": slug, "excerpt": excerpt, "tags": tags, "takeaway": takeaway,
            "cover": cover, "cover_alt": cover_alt,
            "cover_fit": cover_fit,
            "body_html": body_html,
        })
    posts.sort(key=lambda p: p["date"], reverse=True)
    return posts


def post_list_html(posts):
    items = ['<ul class="post-list">']
    for p in posts:
        tags_html = ('<div class="tags">{}</div>'.format(tag_pills(p["tags"]))
                     if p["tags"] else "")
        thumb_html = ""
        li_class = "post-item"
        if p["cover"]:
            li_class += " has-thumb"
            alt = html.escape(p["cover_alt"] or p["title"])
            thumb_html = (
                '<a class="post-thumb" href="/{slug}/" tabindex="-1" aria-hidden="true">'
                '<img src="{src}" alt="{alt}" loading="lazy"></a>').format(
                    slug=p["slug"], src=html.escape(p["cover"]), alt=alt)
        items.append(
            '<li class="{cls}">'
            '<div class="post-item-text">'
            '<div class="date">{date}</div>'
            '<h2><a href="/{slug}/">{title}</a></h2>'
            '<p>{excerpt}</p>{tags}'
            '</div>{thumb}'
            '</li>'.format(cls=li_class, date=p["date_str"], slug=p["slug"],
                           title=p["title"], excerpt=p["excerpt"], tags=tags_html,
                           thumb=thumb_html)
        )
    items.append("</ul>")
    return "\n".join(items)


def doors_html(posts):
    """The four entry points on the home page.

    A first-time visitor otherwise meets an undifferentiated reverse-chronological
    feed with no way in by subject.
    """
    items = ['<ul class="door-grid">']
    for gname, gslug, gdesc, members in TOPIC_GROUPS:
        n = len(group_posts(posts, members))
        items.append(
            '<li class="door"><a href="/topics/{gs}/">'
            '<span class="door-name">{gname}</span>'
            '<span class="door-desc">{gdesc}</span>'
            '<span class="door-count">{n} post{s}</span></a></li>'.format(
                gs=gslug, gname=gname, gdesc=gdesc, n=n, s="" if n == 1 else "s"))
    items.append('</ul>')
    return "".join(items)


def build():
    if PUBLIC_DIR.exists():
        shutil.rmtree(PUBLIC_DIR)
    PUBLIC_DIR.mkdir()

    posts = load_posts()

    # ---- Home page (hero + the most recent posts only) ----
    # The full back catalogue lives at /archive/ so the homepage stays light as
    # the post count grows.
    if posts:
        listing = post_list_html(posts[:HOME_POSTS])
        if len(posts) > HOME_POSTS:
            listing += (
                '<a class="see-all" href="/archive/">'
                'All {n} posts <span aria-hidden="true">&rarr;</span></a>'
            ).format(n=len(posts))
    else:
        listing = '<p class="lede">No posts published yet — drafts are awaiting review.</p>'
    quote_html = ""
    if HOME_QUOTE:
        quote_html = (
            '<figure class="epigraph"><blockquote>“{q}”</blockquote>'
            '<figcaption>— {a}</figcaption></figure>'
        ).format(q=HOME_QUOTE[0], a=HOME_QUOTE[1])
    home = (
        '<section class="hero">'
        '<div class="hero-text">'
        '<div class="eyebrow">{eyebrow}</div>'
        '<h1>{name}</h1>'
        '<p class="lede">{desc}</p>'
        '{quote}'
        '{social}'
        '</div>'
        '{anim}'
        '</section>'
        '<div class="eyebrow">Start here</div>'
        '{doors}'
        '<div class="eyebrow">Latest writing</div>'
        '{listing}'
    ).format(eyebrow=HOME_EYEBROW, name=SITE_NAME, desc=SITE_DESCRIPTION,
             quote=quote_html, social=social_links_html("hero-social"),
             anim=HERO_ANIM, doors=doors_html(posts), listing=listing)
    (PUBLIC_DIR / "index.html").write_text(
        render_page(SITE_NAME, SITE_DESCRIPTION, home,
                    nav_active="home", canonical_path="/", wide=True)
    )

    # ---- Individual post pages ----
    for p in posts:
        filed = tag_pills(p["tags"]) if p["tags"] else "general"
        meta_tags = " · ".join(p["tags"]) if p["tags"] else "Article"
        post_url = "{}/{}/".format(SITE_URL, p["slug"])
        cover_html = ""
        if p["cover"]:
            alt = html.escape(p["cover_alt"] or p["title"])
            # `cover_fit: full` shows the whole image (for banner art with text
            # in it); the default crops to a consistent 3:2 landscape.
            fit = " full" if str(p.get("cover_fit", "")).strip().lower() == "full" else ""
            cover_html = ('<figure class="post-cover{fit}"><img src="{src}" alt="{alt}" '
                          'loading="lazy">{cap}</figure>').format(
                              fit=fit, src=html.escape(p["cover"]), alt=alt,
                              cap=('<figcaption>{}</figcaption>'.format(html.escape(p["cover_alt"]))
                                   if p["cover_alt"] else ""))
        takeaway_html = ""
        if p["takeaway"]:
            takeaway_html = (
                '<div class="takeaway"><span class="takeaway-label">1-minute takeaway</span>'
                '<p>{}</p></div>').format(p["takeaway"])
        inner = (
            '<a class="back" href="/">← All posts</a>'
            '<article class="post">'
            '<div class="meta">{date} · {tags}</div>'
            '<h1>{title}</h1>{cover}{takeaway}{body}'
            '<div class="post-footer"><span>Written by {author}. Filed under {filed}.</span>'
            '{share}</div>'
            '</article>'
        ).format(date=p["date_str"], tags=meta_tags,
                 title=p["title"], cover=cover_html,
                 takeaway=takeaway_html, body=p["body_html"],
                 author=AUTHOR, filed=filed, share=share_button(post_url))
        post_dir = PUBLIC_DIR / p["slug"]
        post_dir.mkdir(exist_ok=True)
        (post_dir / "index.html").write_text(
            render_page("{} — {}".format(p["title"], SITE_NAME),
                        p["excerpt"] or SITE_DESCRIPTION, inner,
                        canonical_path="/{}/".format(p["slug"]), og_type="article",
                        wide=True)
        )

    # ---- Topics: the four doors, the index, and one page per tag ----
    build_topics(posts)
    build_topic_groups(posts)

    # ---- Archive: the full back catalogue ----
    build_archive(posts)

    # ---- Projects page ----
    build_projects()

    # ---- About page (from pages/about.md if present) ----
    build_about()

    # ---- Disclaimer page (linked from the footer) ----
    build_disclaimer()

    # ---- RSS feed ----
    build_rss(posts)

    # ---- Static assets (images, etc.) copied through to /assets ----
    if ASSETS_DIR.exists():
        shutil.copytree(ASSETS_DIR, PUBLIC_DIR / "assets")

    # ---- 404 ----
    nf = ('<div class="eyebrow">404</div><h1 class="page">Page not found</h1>'
          '<p class="lede">That page doesn\'t exist. <a href="/">Back to home</a>.</p>')
    (PUBLIC_DIR / "404.html").write_text(
        render_page("Not found — " + SITE_NAME, "Page not found", nf,
                    canonical_path="/404.html"))

    print("Built {} published posts into public/".format(len(posts)))
    if UNKNOWN_TAGS:
        print("\n  WARNING: {} tag(s) are not curated topics, so their pills link "
              "to pages that don't exist:".format(len(UNKNOWN_TAGS)))
        for t in sorted(UNKNOWN_TAGS):
            print("    - {!r}".format(t))
        print("  Fix the post's `tag:` line, or add the topic to TOPICS.\n")


def group_posts(posts, members):
    """Posts in any of a group's topics, newest first, without duplicates."""
    seen, out = set(), []
    for p in posts:
        if set(p["tags"]) & set(members) and p["slug"] not in seen:
            seen.add(p["slug"])
            out.append(p)
    return out


def build_topic_groups(posts):
    """A landing page per door, listing everything behind it.

    A group that is a single topic (Agentic AI) already has an identical page at
    /topics/<topic>/, so no duplicate is written for it.
    """
    d = PUBLIC_DIR / "topics"
    d.mkdir(exist_ok=True)
    for gname, gslug, gdesc, members in TOPIC_GROUPS:
        if len(members) == 1 and slugify(members[0]) == gslug:
            continue
        items = group_posts(posts, members)
        pills = " ".join(
            '<a class="tag" href="/topics/{}/">{}</a>'.format(slugify(m), m)
            for m in members)
        body = ('<a class="back" href="/topics/">\u2190 All topics</a>'
                '<div class="eyebrow">Browse</div>'
                '<h1 class="page">{gname}</h1>'
                '<p class="lede">{gdesc}</p>'
                '<div class="tags">{pills}</div>'
                '{listing}').format(
                    gname=gname, gdesc=gdesc, pills=pills,
                    listing=post_list_html(items))
        (d / gslug).mkdir(exist_ok=True)
        (d / gslug / "index.html").write_text(
            render_page("{} \u2014 {}".format(gname, SITE_NAME), gdesc, body,
                        nav_active="topics",
                        canonical_path="/topics/{}/".format(gslug), wide=True))


def build_topics(posts):
    # Group published posts by their tags (a post can appear under several topics).
    by_name = {}
    for p in posts:
        for t in p["tags"]:
            by_name.setdefault(t, []).append(p)

    topics_dir = PUBLIC_DIR / "topics"
    topics_dir.mkdir(exist_ok=True)

    # Topics index — the four doors, each holding its constituent topics.
    desc_of = dict(TOPICS)
    cards = ['<div class="eyebrow">Browse</div>',
             '<h1 class="page">Topics</h1>',
             '<p class="lede">Four ways in. Every topic keeps its own page.</p>',
             '<p class="sourcing">All articles are based on publicly available research papers, '
             'technical reports, regulatory documents, court filings, government publications, '
             'or other publicly accessible sources. No article relies on confidential or '
             'non-public information, or proprietary materials.</p>']
    for gname, gslug, gdesc, members in TOPIC_GROUPS:
        n = len(group_posts(posts, members))
        cards.append(
            '<h2 class="group-head" id="{gs}">{gname} '
            '<span class="group-count">{n} post{s}</span></h2>'
            '<p class="group-desc">{gdesc}</p>'.format(
                gs=gslug, gname=gname, gdesc=gdesc, n=n, s="" if n == 1 else "s"))
        cards.append('<ul class="topic-grid">')
        for name in members:
            ts = slugify(name)
            k = len(by_name.get(name, []))
            count = "{} post{}".format(k, "" if k == 1 else "s") if k else "Coming soon"
            cards.append(
                '<li class="topic-card"><a href="/topics/{ts}/">'
                '<span class="topic-name">{name}</span>'
                '<span class="desc">{desc}</span>'
                '<span class="count">{count}</span></a></li>'.format(
                    ts=ts, name=name, desc=desc_of.get(name, ""), count=count))
        cards.append('</ul>')
    (topics_dir / "index.html").write_text(
        render_page("Topics — " + SITE_NAME, "Browse writing by topic",
                    "\n".join(cards), nav_active="topics", canonical_path="/topics/",
                    wide=True))

    # One page per curated topic.
    for name, desc in TOPICS:
        ts = slugify(name)
        items = by_name.get(name, [])
        n = len(items)
        if items:
            body = '<p class="lede">{n} post{s} on {name}.</p>{listing}'.format(
                n=n, s="" if n == 1 else "s", name=name,
                listing=post_list_html(items))
        else:
            body = ('<p class="lede">{desc}</p>'
                    '<p>No posts here yet — check back soon.</p>').format(desc=desc)
        inner = (
            '<a class="back" href="/topics/">← All topics</a>'
            '<div class="eyebrow">Topic</div>'
            '<h1 class="page">{name}</h1>{body}'
        ).format(name=name, body=body)
        d = topics_dir / ts
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(
            render_page("{} — {}".format(name, SITE_NAME),
                        desc, inner,
                        nav_active="topics", canonical_path="/topics/{}/".format(ts)))


def build_projects():
    head = (
        '<div class="page-head">'
        '<div class="page-head-text">'
        '<div class="eyebrow">Building</div>'
        '<h1 class="page">Projects</h1>'
        '<p class="lede">Open-source tools I build around AI safety, evaluation, and '
        'governance. Each links to its repository.</p>'
        '</div>'
        '<img class="page-logo" src="{avatar}" alt="Axiom" width="120" height="120">'
        '</div>'
    ).format(avatar=PROJECT_AVATAR)
    cards = [head,
             '<p class="sourcing">All source code, software, datasets, documentation, and '
             'other project materials are independently developed or derived from publicly '
             'available resources and are not affiliated with, sponsored by, or endorsed by '
             'any individuals or organizations.</p>',
             '<ul class="project-grid">']
    for name, desc, url in PROJECTS:
        cards.append(
            '<li class="project-card">'
            '<a class="card-link" href="{url}" target="_blank" rel="noopener">'
            '<div class="project-body"><span class="project-name">{name} '
            '<span class="project-arrow">↗</span></span>'
            '<span class="project-desc">{desc}</span></div></a>'
            '{share}'
            '</li>'.format(url=url, name=name, desc=desc,
                           share=share_button(url, icon_only=True)))
    cards.append('</ul>')
    d = PUBLIC_DIR / "projects"
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(
        render_page("Projects — " + SITE_NAME,
                    "Open-source AI safety, evaluation, and governance tools by " + AUTHOR,
                    "\n".join(cards), nav_active="projects", canonical_path="/projects/",
                    wide=True))


def build_about():
    about_md = PAGES_DIR / "about.md"
    if about_md.exists():
        page = frontmatter.load(about_md)
        title = page.get("title", "About")
        md.reset()
        body = md.convert(page.content)
    else:
        title = "About"
        body = "<p>{}</p>".format(SITE_DESCRIPTION)
    inner = ('<div class="eyebrow">About</div>'
             '<h1 class="page">{title}</h1>'
             '<div class="prose">{body}</div>').format(title=title, body=body)
    d = PUBLIC_DIR / "about"
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(
        render_page("About — " + SITE_NAME, "About " + AUTHOR, inner,
                    nav_active="about", canonical_path="/about/"))


def build_archive(posts):
    """Every post in one compact chronological list, grouped by month.

    Deliberately title + date + tags only — no excerpts or thumbnails — so it
    stays fast and scannable at hundreds of posts, which is where numbered
    pagination stops being useful.
    """
    parts = ['<div class="eyebrow">Archive</div>',
             '<h1 class="page">All posts</h1>',
             '<p class="lede">{n} post{s}, newest first. '
             'Browse by subject on the <a href="/topics/">Topics</a> page.</p>'.format(
                 n=len(posts), s="" if len(posts) == 1 else "s")]
    current_month = None
    open_list = False
    for p in posts:
        month = (p["date"].year, p["date"].month)
        if month != current_month:
            if open_list:
                parts.append("</ul>")
            current_month = month
            parts.append('<h2 class="archive-month">{}</h2>'.format(
                p["date"].strftime("%B %Y")))
            parts.append('<ul class="archive-list">')
            open_list = True
        day = p["date"].strftime("%d")
        parts.append(
            '<li><span class="archive-day">{day}</span>'
            '<a href="/{slug}/">{title}</a>'
            '<span class="archive-tags">{tags}</span></li>'.format(
                day=day, slug=p["slug"], title=p["title"],
                tags=" · ".join(p["tags"])))
    if open_list:
        parts.append("</ul>")
    d = PUBLIC_DIR / "archive"
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(
        render_page("Archive — " + SITE_NAME,
                    "Every post by " + AUTHOR + ", newest first",
                    "\n".join(parts), nav_active="archive",
                    canonical_path="/archive/", wide=True))


def build_disclaimer():
    body = (
        '<p>The content on this website, including articles, research notes, code, '
        'projects, visualizations, and other materials, reflects my personal work and '
        'opinions unless otherwise stated. It is provided for informational and '
        'educational purposes only.</p>'
        '<p>Unless explicitly indicated, all analyses, projects, and implementations are '
        'developed independently using publicly available information, research '
        'publications, technical documentation, regulations, court decisions, news '
        'reports, or other publicly accessible sources. They do not rely on, incorporate, '
        'or disclose any confidential, proprietary, non-public, or client information '
        'obtained through my employment or professional engagements.</p>'
        '<p>The views expressed on this website are solely my own and do not represent '
        'the views of my employer, clients, or any affiliated organization.</p>'
        '<p>Any references to third-party organizations, products, research, or '
        'publications are for commentary, analysis, or educational purposes only and do '
        'not imply endorsement, sponsorship, or affiliation.</p>'
    )
    inner = ('<div class="eyebrow">Legal</div>'
             '<h1 class="page">Disclaimer</h1>'
             '<div class="prose">{body}</div>').format(body=body)
    d = PUBLIC_DIR / "disclaimer"
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(
        render_page("Disclaimer — " + SITE_NAME,
                    "Disclaimer for " + SITE_NAME, inner,
                    canonical_path="/disclaimer/", footer_disclaimer=False))


def build_rss(posts):
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%a, %d %b %Y %H:%M:%S GMT")
    entries = []
    for p in posts[:20]:
        pub = datetime.datetime.combine(p["date"], datetime.time()).strftime(
            "%a, %d %b %Y %H:%M:%S GMT")
        entries.append(
            "<item><title>{title}</title>"
            "<link>{url}/{slug}/</link>"
            "<guid>{url}/{slug}/</guid>"
            "<pubDate>{pub}</pubDate>"
            "<description>{desc}</description></item>".format(
                title=p["title"], url=SITE_URL, slug=p["slug"],
                pub=pub, desc=p["excerpt"])
        )
    rss = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<rss version="2.0"><channel>'
        "<title>{name}</title><link>{url}</link>"
        "<description>{desc}</description><lastBuildDate>{now}</lastBuildDate>"
        "{items}</channel></rss>"
    ).format(name=SITE_NAME, url=SITE_URL, desc=SITE_DESCRIPTION,
             now=now, items="".join(entries))
    (PUBLIC_DIR / "feed.xml").write_text(rss)


if __name__ == "__main__":
    build()
