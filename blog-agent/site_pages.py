"""Search pages built with the blog: the parent's guide and one page per class.

publish_post.py --rebuild (and --new) regenerates them, so new posts appear in
the guide by themselves. Edit the words here, never in the generated .html.
Only state facts about the school that are already public (homepage, Instagram).
"""
import html
import json
import re

SITE = "https://www.tinytotskindergarten.com"
GUIDE = "preschool-guide-aurangabad.html"
GUIDE_TITLE = "A Parent's Guide to Preschool in Aurangabad"

# Blog topic groups, in the order the guide shows them.
GROUPS = {
    "choosing": ("Choosing and Starting Preschool", "What each class means, when to start and what to look for on a visit."),
    "learning": ("Learning at Home", "Simple ways to build language, little hands and curiosity between school days."),
    "routines": ("Routines, Health and Feelings", "Food, sleep, seasons and big emotions, one calm step at a time."),
    "festivals": ("Festivals with Little Ones", "Joining in the celebrations safely, with crafts small children can manage."),
}

PROGRAMS = [
    {
        "file": "playgroup-aurangabad.html", "name": "Playgroup", "ages": "2–3 years", "icon": "🧒",
        "seo": "Playgroup in Aurangabad (Ages 2–3) | TinyTots Kindergarten",
        "desc": "Playgroup in Aurangabad for ages 2–3 at TinyTots, Adalat Road: sensory play, rhymes and gentle first days at school. See what children learn and book a visit.",
        "h1": "Playgroup in Aurangabad (Ages 2–3)",
        "sub": "A gentle first step away from home, filled with rhymes, sensory play and new friends.",
        "img": ("images/gallery7.jpg", 918, 1200, "Young children sitting together on red chairs outdoors at TinyTots Kindergarten, Aurangabad"),
        "body": """<p>For most children, Playgroup is the first time they spend a morning away from family. That is a big step for a two-year-old, and often a bigger one for the parents. So our Playgroup at TinyTots, on Adalat Road in Aurangabad (Chhatrapati Sambhajinagar), begins with one aim: helping your child feel safe, known and happy with us.</p>
<h3>What Children Learn in Playgroup</h3>
<ul>
<li><strong>Being with others:</strong> sharing, waiting for a turn and playing beside new friends.</li>
<li><strong>Language:</strong> rhymes, songs and stories that give little ones new words, whichever language they speak at home.</li>
<li><strong>Senses and hands:</strong> squeezing, pouring, tearing and pasting. This is how small hands get strong, long before pencils.</li>
<li><strong>Moving with confidence:</strong> dancing, running, climbing and balancing.</li>
<li><strong>Small independence:</strong> putting a toy back, washing hands, asking for help.</li>
</ul>
<h3>Learning That Looks Like Play</h3>
<p>Nobody sits still for long in Playgroup, and nobody should. Our children learned the parts of the body by touching their heads, shoulders and noses and moving along with their teachers. It looks like a game. It is also vocabulary, listening and coordination, all at once.</p>
<h3>If Your Child Cries at First</h3>
<p>Many children do, and it does not mean they are not ready. A short, cheerful goodbye, the same routine each morning and something familiar from home usually help. Tell the teachers what comforts your child, so we can do the same.</p>
<h3>Is Your Child Ready?</h3>
<p>Curiosity about other children and a few minutes of happy play without you nearby are good signs. Our article on <a href="blog/when-should-kids-start-preschool.html">when kids should start preschool</a> goes through them one by one.</p>""",
        "faq": [("What age can my child join Playgroup?", "Playgroup at TinyTots is for children aged 2 to 3 years. Age cut-offs can depend on the admission year, so please ask us which one applies to your child."),
                ("My child does not speak much yet. Is that a problem for joining?", "No. Children arrive with very different amounts of language, and songs, stories and play give them plenty of chances to listen and join in. If you are worried about your child's speech, please also speak to your paediatrician.")],
        "posts": ["when-should-kids-start-preschool", "fun-home-activities-toddlers", "helping-child-navigate-emotions"],
    },
    {
        "file": "nursery-school-aurangabad.html", "name": "Nursery", "ages": "3–4 years", "icon": "🎨",
        "seo": "Nursery School in Aurangabad (Ages 3–4) | TinyTots",
        "desc": "Nursery school in Aurangabad for ages 3–4 at TinyTots, Adalat Road. Early literacy, numbers, art and confidence through hands-on play. Book a visit.",
        "h1": "Nursery School in Aurangabad (Ages 3–4)",
        "sub": "The year of “why?”: early words and numbers, art, stories and growing confidence.",
        "img": ("images/gallery10.JPG", 1200, 800, "Children laughing during a hands-on activity at TinyTots Kindergarten, Aurangabad"),
        "body": """<p>Three-year-olds want to know everything. Nursery at TinyTots in Aurangabad (Chhatrapati Sambhajinagar) is built around that curiosity. There is a little more structure than in Playgroup, but children still learn mainly by touching, sorting, making and asking.</p>
<h3>What Children Learn in Nursery</h3>
<ul>
<li><strong>Early literacy:</strong> listening to stories, playing with sounds and recognising a few letters.</li>
<li><strong>Early numbers:</strong> counting real objects, sorting by colour and size, and spotting patterns.</li>
<li><strong>Creative expression:</strong> painting, craft, music and pretend play.</li>
<li><strong>Hand control:</strong> threading, tearing, pasting and colouring, which prepare fingers for writing.</li>
<li><strong>Independence:</strong> opening a tiffin, managing shoes and saying how they feel.</li>
</ul>
<h3>Why We Do Not Rush Writing</h3>
<p>Parents often ask when their child will start writing. Hands that have had months of dough, crayons and beads find it far easier when the time comes. You can help at home too: our <a href="blog/fine-motor-activities-before-writing.html">fine motor activities</a> use things already in your kitchen.</p>
<h3>Puzzles, Dance and Many Ways to Be Clever</h3>
<p>Our teaching draws on Howard Gardner's idea that children are clever in different ways. One child understands a pattern by building it, another by dancing it. So a TinyTots week makes room for both: strip puzzles and matching games on one side, and circle dances with bright dupattas on the other.</p>
<h3>Joining Nursery Without Playgroup</h3>
<p>That is fine. Many children start school at three. They may need a little longer to settle, and a patient first few weeks at home and at school makes all the difference.</p>""",
        "faq": [("What is the age for Nursery admission?", "Nursery at TinyTots is for children aged 3 to 4 years. Age cut-offs can depend on the admission year, so please ask us which one applies to your child."),
                ("Can my child join Nursery without attending Playgroup?", "Playgroup is helpful, but many children start school at Nursery age. Ask us about seats, and tell the teachers if this will be your child's first school.")],
        "posts": ["fine-motor-activities-before-writing", "reading-aloud-to-preschoolers", "raising-bilingual-child-marathi-hindi-english"],
    },
    {
        "file": "jr-kg-aurangabad.html", "name": "Jr KG", "ages": "4–5 years", "icon": "📖",
        "seo": "Jr KG in Aurangabad (LKG, Ages 4–5) | TinyTots Kindergarten",
        "desc": "Jr KG (LKG) in Aurangabad for ages 4–5 at TinyTots, Adalat Road. Pre-reading, early maths, speaking and problem solving through play. Book a visit.",
        "h1": "Jr KG in Aurangabad (Ages 4–5)",
        "sub": "Sounds become words, counting becomes maths, and shy voices find the microphone.",
        "img": ("images/gallery9.JPG", 1200, 800, "Teacher guiding a child's hand while writing at TinyTots Kindergarten, Aurangabad"),
        "body": """<p>Jr KG, called LKG in many schools, is the year when early skills start to join up. Children who have been singing sounds begin to see them in words. Children who have been counting blocks begin to ask how many are left. At TinyTots in Aurangabad (Chhatrapati Sambhajinagar), we keep that work active and joyful.</p>
<h3>What Children Learn in Jr KG</h3>
<ul>
<li><strong>Pre-reading:</strong> linking letters with sounds and beginning to read simple words.</li>
<li><strong>Maths ideas:</strong> writing numbers, comparing more and less, and making patterns.</li>
<li><strong>Vocabulary and speaking:</strong> describing, retelling and explaining an idea to others.</li>
<li><strong>Problem solving:</strong> puzzles, logic games and simple experiments.</li>
<li><strong>Working together:</strong> small group projects where everyone has a part.</li>
</ul>
<h3>Finding a Voice</h3>
<p>Speaking up is something we practise, not something we wait for. During the school's Community Helpers activity, children came dressed as pilots, doctors, chefs and police officers, then stepped up to a microphone to introduce the helper they had become. For a child, that is a lot of courage in a very small costume.</p>
<h3>Asking and Exploring</h3>
<p>At the school's Science Exhibition, children stood beside their models and explained them to visitors: landforms, animal homes, a food pyramid, colour mixing and simple water experiments. Explaining an idea to someone else is one of the best ways to understand it.</p>
<h3>How You Can Help at Home</h3>
<p>Ten minutes with a book each day does more than a page of copying. See our guide to <a href="blog/reading-aloud-to-preschoolers.html">reading aloud to preschoolers</a> for easy ways to begin, even with a child who wriggles.</p>""",
        "faq": [("Is Jr KG the same as LKG?", "Yes. Jr KG (Junior KG) and LKG (Lower KG) are two names for the same stage, usually for children aged 4 to 5 years."),
                ("Can my child join TinyTots directly in Jr KG?", "Please ask us about seats for the year you need. If your child has not been to school before, or is moving from another school, a visit is the best way to talk through settling in.")],
        "posts": ["reading-aloud-to-preschoolers", "screen-time-toddlers-preschoolers", "raising-bilingual-child-marathi-hindi-english"],
    },
    {
        "file": "sr-kg-aurangabad.html", "name": "Sr KG", "ages": "5–6 years", "icon": "🚀",
        "seo": "Sr KG in Aurangabad (UKG, Ages 5–6) | TinyTots Kindergarten",
        "desc": "Sr KG (UKG) in Aurangabad for ages 5–6 at TinyTots, Adalat Road. Reading, numeracy, confidence and readiness for Class 1. Book a school visit.",
        "h1": "Sr KG in Aurangabad (Ages 5–6)",
        "sub": "The bridge to Class 1: reading, numbers, independence and the confidence to use them.",
        "img": ("images/gallery4.jpg", 1200, 1200, "Child in a green graduation cap and gown at TinyTots Kindergarten, Aurangabad"),
        "body": """<p>Sr KG, called UKG in many schools, is the last year before primary school. Parents naturally think about reading and sums, and we take those seriously. But a child who can listen, ask for help, look after a school bag and recover from a small mistake will also find Class 1 much easier. At TinyTots in Aurangabad (Chhatrapati Sambhajinagar), we work on both.</p>
<h3>What Children Learn in Sr KG</h3>
<ul>
<li><strong>Reading and writing:</strong> reading short sentences with growing fluency and writing simple words.</li>
<li><strong>Numeracy:</strong> adding and taking away small numbers with real objects first, then on paper.</li>
<li><strong>Critical thinking:</strong> puzzles, questions and explaining “how do you know?”</li>
<li><strong>Listening:</strong> following instructions with two or three steps.</li>
<li><strong>Independence:</strong> managing belongings and sorting out small problems with friends.</li>
</ul>
<h3>Confidence on the Stage</h3>
<p>Our Sr KG students brought Dussehra alive on the school stage this year. Learning a part, waiting for a cue and performing for an audience teaches memory, teamwork and nerve in a way no worksheet can.</p>
<h3>Ready for Class 1</h3>
<p>Readiness is not a race. Children arrive at reading at different times, and a child who feels capable keeps trying. If you are unsure how your child is getting on, talk to us early in the year, when there is plenty of time to help.</p>
<h3>Check the Age Rule Early</h3>
<p>The age rule for Class 1 is set by the state and matters most in this year. Ask your chosen primary school about its cut-off before you plan. Our comparison of <a href="blog/playgroup-nursery-jr-kg-sr-kg-difference.html">Playgroup, Nursery, Jr KG and Sr KG</a> shows how the four years fit together.</p>""",
        "faq": [("Is Sr KG the same as UKG?", "Yes. Sr KG (Senior KG) and UKG (Upper KG) are two names for the same stage, usually for children aged 5 to 6 years, just before Class 1."),
                ("Can my child join only for Sr KG?", "Please ask us about seats for the year you need, and visit with your child so that we can understand what they already know and enjoy.")],
        "posts": ["reading-aloud-to-preschoolers", "calm-bedtime-routine-preschoolers", "how-to-choose-preschool-aurangabad"],
    },
]


def esc(s):
    return html.escape(str(s), quote=True).replace("&#x27;", "'")


def _ld(obj):
    return ('    <script type="application/ld+json">\n'
            + "\n".join("    " + l for l in json.dumps(obj, indent=2, ensure_ascii=False).splitlines())
            + "\n    </script>\n")


def _faq(items):
    rows = "".join(
        f'            <details class="faq-item">\n                <summary class="faq-question">{esc(q)}</summary>\n'
        f'                <div class="faq-answer"><p>{esc(a)}</p></div>\n            </details>\n' for q, a in items)
    return ('    <section class="faq">\n        <h2>Questions Parents Ask</h2>\n        <div class="faq-list">\n'
            + rows + "        </div>\n    </section>\n")


def _page(template, *, file, seo, desc, h1, sub, img, main, crumbs, faq, about=None):
    """Wrap content in the same head, menu and footer as the blog posts."""
    url = f"{SITE}/{file}"
    src, w, h, alt = img
    t = template
    t = re.sub(r'    <meta name="keywords"[^\n]*\n', "", t)
    t = re.sub(r'    <meta property="article:published_time"[^\n]*\n', "", t)
    t = t.replace('content="article"', 'content="website"')
    ld = _ld({"@context": "https://schema.org", "@type": "WebPage", "@id": url, "url": url, "name": h1,
              "description": desc, "inLanguage": "en-IN", "primaryImageOfPage": f"{SITE}/{src}",
              "about": about or {"@id": SITE + "/#school"},
              "publisher": {"@type": "Preschool", "@id": SITE + "/#school", "name": "TinyTots Kindergarten", "url": SITE + "/"}})
    ld += _ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]})
    ld += _ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    t = re.sub(r'    <script type="application/ld\+json">\n\{\{SCHEMA_POSTING\}\}.*?\{\{SCHEMA_BREADCRUMB\}\}\n    </script>\n',
               lambda m: ld, t, flags=re.S)
    t = re.sub(r'    <!-- Blog Post -->.*?    <!-- Footer -->', lambda m: main + "    <!-- Footer -->", t, flags=re.S)
    for k, v in {"SEO_TITLE": esc(seo), "TWITTER_TITLE": esc(seo), "DESCRIPTION": esc(desc), "URL": url,
                 "OG_IMAGE": f"{SITE}/{src}", "PRECONNECT": "", "H1": esc(h1), "HERO_SUBTITLE": esc(sub)}.items():
        t = t.replace("{{" + k + "}}", v)
    return t.replace("../", "")


def _article(img, body):
    src, w, h, alt = img
    body = "\n".join("                " + l for l in body.strip().splitlines())
    return f'''    <section class="blog-posts">
        <article class="blog-post-full">
            <div class="blog-post-image blog-post-image--tall">
                <img src="{src}" alt="{esc(alt)}" width="{w}" height="{h}" fetchpriority="high">
            </div>
            <div class="blog-post-content">
{body}
            </div>
        </article>
    </section>
'''


VISIT = '''    <div class="blog-back">
        <a href="/#contact" class="btn-primary">Book a School Visit</a>
        <p class="page-contact">Behind Royal Enfield Showroom, Adalat Road, Aurangabad (Chhatrapati Sambhajinagar) 431005<br>
        Call <a href="tel:+919225560007">+91 9225560007</a> or <a href="https://wa.me/919225560007" target="_blank" rel="noopener">message us on WhatsApp</a></p>
    </div>
'''


def build(template, posts):
    """Return {filename: html}. `posts` must be newest first."""
    by = {p["slug"]: p for p in posts}
    out = {}
    for prog in PROGRAMS:
        others = "".join(f'<li><a href="{o["file"]}">{o["name"]} (ages {o["ages"]})</a></li>\n' for o in PROGRAMS if o is not prog)
        reads = "".join(f'<li><a href="blog/{s}.html">{esc(by[s]["title"])}</a></li>\n' for s in prog["posts"] if s in by)
        body = (prog["body"].strip() + "\n<h3>Fees and Admission</h3>\n"
                "<p>Fees vary by class. For current fees and seats, <a href=\"/#contact\">send us a message</a> or call "
                "<a href=\"tel:+919225560007\">+91 9225560007</a>. Better still, come with your child, look around and ask our teachers anything.</p>\n"
                f'<div class="blog-related">\n<h3>Helpful Reading</h3>\n<ul>\n{reads}<li><a href="{GUIDE}">{esc(GUIDE_TITLE)}</a></li>\n</ul>\n</div>\n'
                f'<div class="blog-related">\n<h3>Our Other Classes</h3>\n<ul>\n{others}</ul>\n</div>')
        url = f"{SITE}/{prog['file']}"
        out[prog["file"]] = _page(
            template, file=prog["file"], seo=prog["seo"], desc=prog["desc"], h1=prog["h1"], sub=prog["sub"], img=prog["img"],
            main=_article(prog["img"], body) + _faq(prog["faq"]) + VISIT, faq=prog["faq"],
            crumbs=[("Home", SITE + "/"), (prog["h1"], url)],
            about={"@type": "Service", "name": f"{prog['name']} at TinyTots Kindergarten", "serviceType": prog["name"],
                   "audience": {"@type": "PeopleAudience", "suggestedMinAge": int(prog["ages"][0]), "suggestedMaxAge": int(prog["ages"][2])},
                   "areaServed": "Aurangabad (Chhatrapati Sambhajinagar)", "provider": {"@id": SITE + "/#school"}})

    steps = "".join(f'<li><strong><a href="{p["file"]}">{p["name"]}</a> ({p["ages"]}):</strong> {esc(p["sub"])}</li>\n' for p in PROGRAMS)
    sections = ""
    for key, (title, intro) in GROUPS.items():
        items = [p for p in posts if p.get("group") == key]
        if items:
            sections += f"<h3>{esc(title)}</h3>\n<p>{esc(intro)}</p>\n<ul>\n" + "".join(
                f'<li><a href="blog/{p["slug"]}.html">{esc(p["title"])}</a>: {esc(p["card_text"])}</li>\n' for p in items) + "</ul>\n"
    body = f"""<p>Choosing a preschool raises a lot of questions at once. Is my child old enough? What is the difference between Nursery and Jr KG? What should I look at when I visit? This guide brings the answers together in one place, from TinyTots Kindergarten, which has cared for young children for more than 24 years in Aurangabad (Chhatrapati Sambhajinagar).</p>
<h3>The Four Preschool Years</h3>
<p>Most preschools in the city follow the same four steps. Jr KG is also called LKG, and Sr KG is also called UKG.</p>
<ul>
{steps}</ul>
<p>Ages are a guide. Cut-offs can differ by school and admission year, so confirm them before you apply.</p>
<h3>How to Decide, in Five Steps</h3>
<ol>
<li><strong>Look at your child first.</strong> Think about temperament, naps and the language you speak at home. <a href="blog/when-should-kids-start-preschool.html">These signs of readiness</a> can help.</li>
<li><strong>Keep the journey short.</strong> A calm trip each morning matters more than an impressive building far away.</li>
<li><strong>Visit while children are there.</strong> Watch how teachers speak to a child who is upset. It tells you more than a brochure.</li>
<li><strong>Ask the practical questions.</strong> Pick-up safety, toilets, class size and how the school contacts you. Take <a href="blog/how-to-choose-preschool-aurangabad.html">our visit checklist</a> with you, and use it on us too.</li>
<li><strong>Compare two or three schools.</strong> Then trust how you and your child felt.</li>
</ol>
<h3>What Good Early Learning Looks Like</h3>
<p>Young children learn by doing. Look for blocks, stories, art, music and movement within reach, and children's own work on the walls. At TinyTots our approach draws on Glenn Doman, Jean Piaget and Howard Gardner, which in everyday terms means using all the senses, letting children discover things for themselves and respecting that every child is clever in a different way.</p>
<p>It also means learning beyond the classroom table. This year our children explained their models at a Science Exhibition, ran races on Sports Day, dressed up as community helpers and played games with their grandparents on Grandparents' Day.</p>
{sections}<h3>Come and See Us</h3>
<p>Reading helps, but a visit answers more. We are behind the Royal Enfield Showroom on Adalat Road, open Monday to Saturday from 9:30 AM to 12:00 PM. <a href="/#contact">Book a visit</a> and bring your little one along.</p>"""
    faq = [("At what age should a child start preschool?", "Many children start with Playgroup at 2 to 3 years, but starting later with Nursery or Jr KG is also fine. Readiness, such as managing short separations and showing interest in other children, matters as much as age."),
           ("What is the difference between LKG, UKG, Jr KG and Sr KG?", "They are different names for the same two years. LKG and Jr KG are for children aged about 4 to 5. UKG and Sr KG are for children aged about 5 to 6, just before Class 1."),
           ("How much does preschool cost in Aurangabad?", "Fees differ by school and by class. Ask each school for the full yearly cost, including anything charged separately, so you can compare fairly. For TinyTots fees, call +91 9225560007 or visit us on Adalat Road.")]
    img = ("images/hero.JPG", 1600, 1292, "Children in uniform sitting with their school bags at TinyTots Kindergarten, Aurangabad")
    out[GUIDE] = _page(
        template, file=GUIDE, seo="Preschool in Aurangabad: A Parent's Guide | TinyTots",
        desc="A parent's guide to preschool in Aurangabad: the right age, Playgroup to Sr KG explained, what to check on a visit and tips for home, from TinyTots teachers.",
        h1=GUIDE_TITLE, sub="The right age, the right class and the right questions, from a school that has welcomed little ones for over 24 years.",
        img=img, main=_article(img, body) + _faq(faq) + VISIT, faq=faq,
        crumbs=[("Home", SITE + "/"), (GUIDE_TITLE, f"{SITE}/{GUIDE}")])
    return out


def sitemap(lastmod):
    rows = ""
    for f, src in [(GUIDE, "images/hero.JPG")] + [(p["file"], p["img"][0]) for p in PROGRAMS]:
        rows += (f"  <url>\n    <loc>{SITE}/{f}</loc>\n    <lastmod>{lastmod}</lastmod>\n    <changefreq>monthly</changefreq>\n"
                 f"    <priority>0.9</priority>\n    <image:image>\n      <image:loc>{SITE}/{src}</image:loc>\n    </image:image>\n  </url>\n")
    return rows
