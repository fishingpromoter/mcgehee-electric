#!/usr/bin/env python3
"""Static site generator for McGehee Electric. Run: python3 build.py  -> ./dist"""
import json, os, shutil, html
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
SITE = "https://mcgeheeelectric.com/"   # production canonical base
STAGING = True                           # noindex + form disabled while on bryantmjones.com
TODAY = date.today().isoformat()

BIZ = {
    "name": "McGehee Electric LLC",
    "phone": "(334) 273-5500", "tel": "+13342735500",
    "email": "mcgeheeelectric@aol.com",
    "street": "2916 Brevard Ave", "city": "Montgomery", "region": "AL", "zip": "36109",
    "lat": 32.3899797, "lng": -86.265125,
    "maps": "https://www.google.com/maps?cid=16624572065683134472",
    "reviews": "https://search.google.com/local/reviews?placeid=&cid=217693757270368775",
}
MAPS_REVIEWS = "https://www.google.com/maps?cid=16624572065683134472"
RATING, RATING_COUNT = "4.7", 24   # Google Business Profile, checked 2026-12-04

# Verbatim Google reviews (reviewer name as shown on Google). Do not edit wording.
REVIEWS = [
    ("Lori Arnold", 5, "Highly recommend McGehee Electric LLC! Donald, John, and Jake are professional, efficient, and deeply knowledgeable. They go beyond the call of duty! They address every detail, large and small. It’s a huge relief finding a local, licensed Master Electrician who delivers transparent pricing and 100% code-compliant work. They truly live up to their reputation as a top-rated contractor in Montgomery. I have used them several times in my life. I have recommended them to friends and they never disappoint!\nExceptional customer service from start to finish!"),
    ("Keena Cauthen", 5, "Quick, responsive, efficient and thorough. While my windows were being replaced, a screw went through a wire. Discovered on Sat, called,  and he came very quickly, identified the specific issue, and got it fixed and back to code.  While it was an emergency weekend call, it was not expensive, and was fixed very quickly.  100% will be using again (hopefully not for an emergency!) 😀"),
    ("Gabriel J. Lopez", 5, "Absolute professional and honest guys. Could not recommend them enough for all your electrical needs. They work neat and with attention to detail."),
    ("Daniel Gillenwater", 5, "McGehee Electric has done an amazing job for us on multiple occasions. Most recently they helped with the installation of a security system. They did a great job and always responded quickly."),
    ("Stacey Boothe", 5, "These guys are awesome.  Called early morning on a Monday for an A/C plug.  Were at my house within an hour and had my plug going within 10 minutes.  J and A were clean cut, friendly, swift.  Best money I’ve ever spent for such quick service.  Appreciate you guys!!"),
    ("Roscoe Howell", 5, "Just had our kitchen florescent lighting converted to LED.  Mr. McGehee did an outstanding job at a reasonable rate.  I would most certainly use him again and would recommend him most highly."),
    ("Kenneth Stringfellow", 5, "John did the labor by himself and a very professional job and his company furnished the materials all to help a 80 year old disabled green beret veteran so he can be took care of God Bless yall and we thank yall with all our hearts."),
    ("JR Palmer", 5, "McGehee Electric ran all the cat 6 wiring at our church for the new camera system. They also set up our outdoor lights to come on dusk to dawn."),
    ("ron brown", 5, "I’ve used McGehee electric on a number of occasions for my own personally use as well as working with as a contractor. They’re very knowledgeable, hard-working, and very fair. Always done a good job. John is a super tech and would highly recommend."),
    ("Jamise Osserman", 4, "McGehee Electric has been doing my electrical work for the last five years.  I have three rentals and they have all needed a bit of work. I had been trying to find an electrician that I felt comfortable with for  awhile.\n\nIn all of my interactions with Mr McGehee he has been polite, courteous and professional.\nHe has also patiently explained different aspects of the jobs that needed to be done.\n\nHis associates are also very well trained\nand courteous. I have felt comfortable allowing them to  work on my properties when I couldn't be there.\n\nThe only problem I have had so far was one time I made the mistake of not leaving a key with anyone else except Mr McGehee and the person who was suppose to do cosmetic work quit because she could not get Mr McGehee to return her phone calls nor leave the key for her.  Apart from that everything has been excellent."),
    ("Tyler Brannon", 5, "Very knowledgeable Electrician. He has been in the industry for a long time. Also one of the nicest human beings I have ever met. Give him a call for all of your electrical needs!! You wont regret it."),
    ("Dean Henderson", 5, "Does great work, 45+ years experience. Up to date on city, country and state electrical codes. Competitive prices and free estimates."),
    ("Gas Flunky", 5, "I have used McGehee Electric for many years and they have always done the job right and in a timely manner I would recommend them to anyone who is in need of Electrical work thank you Mr.Mcgehee"),
    ("William Christian", 5, "I really enjoyed working with Donald and John and appreciate them making it painless for us."),
    ("Tammy Davis", 5, "Team arrived & performed  the service with professionalism & with no interruption to family activity."),
    ("D. Lopez Rubio", 5, "They are fair and good 👍🏽 thank you"),
    ("Amanda Wells", 5, "Awesome service, very efficient"),
    ("Raquel Gómez", 5, "Thank you Mr. McGehee"),
    ("George Dekle", 5, "Awesome"),
    ("Thomas Smith", 1, "They are unorganized."),
]
FEATURED = REVIEWS[:6]

AREAS = ["Montgomery", "Prattville", "Wetumpka", "Pike Road", "Millbrook", "Tallassee"]

NAV = [
    ("Residential", "residential-electrical-services/"),
    ("Commercial", "commercial-electrical-contractor/"),
    ("Panel Upgrades", "electrical-panel-upgrades-montgomery-al/"),
    ("Generators", "generator-installation-service-montgomery-al/"),
    ("About", "about-us/"),
    ("Reviews", "reviews/"),
    ("Blog", "blog/"),
    ("Contact", "contact-us/"),
]
SERVICES = [
    ("Residential Electrical Services", "residential-electrical-services/", "Repairs, outlets, lighting, rewiring and safety inspections for Montgomery homes."),
    ("Commercial Electrical Contractor", "commercial-electrical-contractor/", "Commercial and industrial wiring, lighting, panels and troubleshooting."),
    ("Electrical Panel Upgrades", "electrical-panel-upgrades-montgomery-al/", "Fuse box to breaker panel change-outs and 100A to 200A service upgrades."),
    ("Generator Installation", "generator-installation-service-montgomery-al/", "Whole-home standby generators, transfer switches and service."),
    ("Aluminum Wiring & Rewiring", "aluminum-wiring-rewiring-montgomery-al/", "Inspection and repair of aluminum branch wiring and whole-home rewiring."),
]
LOCATIONS = [
    ("Montgomery", "electrician-montgomery-al/"),
    ("Prattville", "electrician-prattville-al/"),
    ("Wetumpka", "electrician-wetumpka-al/"),
    ("Pike Road", "electrician-pike-road-al/"),
    ("Millbrook", "electrician-millbrook-al/"),
]

BOLT = '<svg aria-hidden="true" viewBox="0 0 24 24" width="28" height="28"><path fill="currentColor" d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>'
PHONE_ICON = '<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'

def esc(s): return html.escape(s, quote=True)

def img(prefix, name, alt, w, h, cls="", eager=False, sizes=None):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img src="{prefix}images/{name}.webp" alt="{esc(alt)}" width="{w}" height="{h}" {load}{c}>'

IMGS = {  # name: (w,h)
    "montgomery-skyline": (1920, 1281), "mcgehee-work-1": (600, 800),
    "donald-mcgehee-master-electrician": (800, 1067), "iaei-member": (400, 400),
    "visa-mastercard": (230, 300), "commercial-electrical-work": (800, 1071),
    "residential-electrical-work": (588, 784), "electrical-fire-repair": (407, 305),
    "junction-box-service": (407, 305), "320-amp-service-repair": (402, 305), "outlet": (377, 282),
}
def pic(prefix, name, alt, cls="", eager=False):
    w, h = IMGS[name]; return img(prefix, name, alt, w, h, cls, eager)

# ---------- schema ----------
def org_schema():
    return {
        "@type": "Electrician", "@id": SITE + "#business",
        "name": BIZ["name"], "url": SITE,
        "telephone": BIZ["tel"], "email": BIZ["email"],
        "image": SITE + "images/donald-mcgehee-master-electrician.jpg",
        "priceRange": "$$",
        "description": "Alabama licensed master electrician serving Montgomery and the River Region with residential and commercial electrical services since 2013.",
        "address": {"@type": "PostalAddress", "streetAddress": BIZ["street"], "addressLocality": BIZ["city"],
                     "addressRegion": BIZ["region"], "postalCode": BIZ["zip"], "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": BIZ["lat"], "longitude": BIZ["lng"]},
        "hasMap": BIZ["maps"],
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:30", "closes": "17:30"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "12:00"}],
        "areaServed": [{"@type": "City", "name": f"{a}, AL"} for a in AREAS],
        "foundingDate": "2013-07-17",
        "founder": {"@type": "Person", "name": "Donald McGehee", "jobTitle": "Master Electrician"},
        "hasCredential": {"@type": "EducationalOccupationalCredential", "credentialCategory": "license",
                          "name": "Alabama Master Electrician License #19547"},
        "memberOf": {"@type": "Organization", "name": "International Association of Electrical Inspectors"},
        "paymentAccepted": "Visa, Mastercard",
        "sameAs": [BIZ["maps"]],
        "aggregateRating": {"@type": "AggregateRating", "ratingValue": RATING, "reviewCount": RATING_COUNT, "bestRating": "5", "worstRating": "1"},
    }

def breadcrumb_schema(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(trail)]}

def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def service_schema(name, slug, desc):
    return {"@type": "Service", "name": name, "serviceType": name, "description": desc, "url": SITE + slug,
            "provider": {"@id": SITE + "#business"},
            "areaServed": [{"@type": "City", "name": f"{a}, AL"} for a in AREAS]}

def faq_html(faqs):
    items = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs)
    return f'<section class="faq"><h2>Frequently Asked Questions</h2>{items}</section>'

# ---------- layout ----------
def layout(p, slug, title, desc, body, schema_extra=(), trail=None, og_image="montgomery-skyline"):
    canonical = SITE + slug
    robots = "noindex, nofollow" if STAGING else "index, follow, max-image-preview:large"
    graph = [org_schema(), {"@type": "WebPage", "@id": canonical, "url": canonical, "name": title,
             "description": desc, "isPartOf": {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": BIZ["name"]},
             "about": {"@id": SITE + "#business"}}]
    if trail: graph.append(breadcrumb_schema(trail))
    graph += list(schema_extra)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    nav = "".join(f'<li><a href="{p}{u}"{" aria-current=\"page\"" if u == slug else ""}>{n}</a></li>' for n, u in NAV)
    crumbs = ""
    if trail and len(trail) > 1:
        parts = [f'<a href="{p}{u}">{esc(n)}</a>' for n, u in trail[:-1]] + [f'<span aria-current="page">{esc(trail[-1][0])}</span>']
        crumbs = f'<nav class="crumbs wrap" aria-label="Breadcrumb">{" / ".join(parts)}</nav>'
    svc_links = "".join(f'<li><a href="{p}{u}">{n}</a></li>' for n, u, _ in SERVICES)
    loc_links = "".join(f'<li><a href="{p}{u}">Electrician in {n}, AL</a></li>' for n, u in LOCATIONS)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BIZ['name']}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}images/{og_image}.jpg">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b2545">
<meta name="geo.region" content="US-AL"><meta name="geo.placename" content="Montgomery">
<meta name="geo.position" content="{BIZ['lat']};{BIZ['lng']}"><meta name="ICBM" content="{BIZ['lat']}, {BIZ['lng']}">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{p}css/style.css" as="style">
<link rel="stylesheet" href="{p}css/style.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap">Licensed Alabama Master Electrician &middot; License #19547 &middot; <a href="tel:{BIZ['tel']}">{BIZ['phone']}</a></div></div>
<header class="site-header"><div class="wrap hdr">
<a class="brand" href="{p}" aria-label="{BIZ['name']} home">{BOLT}<span><strong>McGehee Electric</strong><small>LLC &middot; Montgomery, AL</small></span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="menu">Menu</button>
<nav id="menu" class="menu" aria-label="Main"><ul>{nav}</ul></nav>
<a class="btn btn-call hdr-call" href="tel:{BIZ['tel']}">{PHONE_ICON}<span>{BIZ['phone']}</span></a>
</div></header>
{crumbs}
<main id="main">
{body}
</main>
<section class="cta-band"><div class="wrap">
<h2>Need an electrician in the River Region?</h2>
<p>Talk directly with a licensed master electrician. Free estimates.</p>
<p class="cta-row"><a class="btn btn-accent" href="tel:{BIZ['tel']}">{PHONE_ICON}<span>Call {BIZ['phone']}</span></a> <a class="btn btn-ghost" href="{p}contact-us/">Request a Free Estimate</a></p>
</div></section>
<footer class="site-footer"><div class="wrap foot">
<div><p class="brand brand-foot">{BOLT}<span><strong>McGehee Electric LLC</strong></span></p>
<address>{BIZ['street']}<br>{BIZ['city']}, {BIZ['region']} {BIZ['zip']}<br><a href="tel:{BIZ['tel']}">{BIZ['phone']}</a><br><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></address>
<p>Mon&ndash;Fri 7:30 AM &ndash; 5:30 PM<br>Sat 9:00 AM &ndash; 12:00 PM<br>Sun closed</p>
<p><a href="{BIZ['maps']}" rel="noopener" target="_blank">Find us on Google Maps</a></p></div>
<div><h2>Services</h2><ul>{svc_links}</ul></div>
<div><h2>Service Areas</h2><ul>{loc_links}</ul></div>
<div><h2>Company</h2><ul><li><a href="{p}about-us/">About Us</a></li><li><a href="{p}reviews/">Reviews</a></li><li><a href="{p}blog/">Blog</a></li><li><a href="{p}contact-us/">Contact Us</a></li></ul>
<p class="badges">{pic(p, "iaei-member", "International Association of Electrical Inspectors member")}{pic(p, "visa-mastercard", "We accept Visa and Mastercard")}</p></div>
</div>
<div class="wrap legal"><p>&copy; {date.today().year} McGehee Electric LLC. Alabama Master Electrician License #19547. All rights reserved. Website by <a href="https://fishingpromoter.com">FishingPromoter</a>.</p></div>
</footer>
<a class="mobile-call" href="tel:{BIZ['tel']}">{PHONE_ICON}<span>Call Now</span></a>
<script src="{p}js/site.js" defer></script>
</body>
</html>
'''

def hero(p, h1, lead, img_name=None, small=False):
    bg = pic(p, img_name or "montgomery-skyline", "Downtown Montgomery, Alabama at night", "hero-bg", eager=True)
    cls = "hero hero-sm" if small else "hero"
    return f'''<section class="{cls}">{bg}<div class="wrap hero-inner">
<h1>{h1}</h1><p class="lead">{lead}</p>
<p class="cta-row"><a class="btn btn-accent" href="tel:{BIZ['tel']}">{PHONE_ICON}<span>Call {BIZ['phone']}</span></a> <a class="btn btn-ghost" href="{p}contact-us/">Get a Free Estimate</a></p>
</div></section>'''

TRUST = '''<ul class="trust wrap">
<li><strong>Master Electrician</strong><span>Alabama License #19547</span></li>
<li><strong>25+ Years</strong><span>Experience in the River Region</span></li>
<li><strong>Licensed &amp; Insured</strong><span>Permits pulled on every job that needs one</span></li>
<li><strong>4.7&#9733; on Google</strong><span>From 24 customer reviews</span></li>
</ul>'''

def review_card(name, stars, text):
    body = "".join(f"<p>{esc(par)}</p>" for par in text.split("\n") if par.strip())
    return (f'<figure class="quote"><div class="stars" role="img" aria-label="{stars} out of 5 stars">{"&#9733;" * stars}{"&#9734;" * (5 - stars)}</div>'
            f'<blockquote>{body}</blockquote><figcaption>&mdash; {esc(name)}, Google review</figcaption></figure>')

def review_block(p):
    cards = "".join(review_card(*r) for r in FEATURED)
    return f'''<section class="review wrap" aria-labelledby="rev-h">
<h2 id="rev-h">What Customers Say</h2>
<p class="rating-sum"><span class="stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span> <strong>{RATING} out of 5</strong> from {RATING_COUNT} Google reviews</p>
<div class="quotes">{cards}</div>
<p><a class="more" href="{p}reviews/">Read all reviews</a> &middot; <a href="{MAPS_REVIEWS}" target="_blank" rel="noopener">See us on Google</a></p>
</section>'''

def svc_cards(p, exclude=None):
    cards = "".join(f'<li class="card"><h3><a href="{p}{u}">{n}</a></h3><p>{d}</p></li>' for n, u, d in SERVICES if u != exclude)
    return f'<ul class="cards">{cards}</ul>'

def areas_block(p, current=None):
    li = "".join(f'<li><a href="{p}{u}">{n}</a></li>' if u != current else f'<li><strong>{n}</strong></li>' for n, u in LOCATIONS)
    return f'<section class="areas wrap"><h2>Areas We Serve</h2><ul class="pills">{li}<li>Tallassee</li><li>Autauga &amp; Elmore Counties</li></ul></section>'

SERVICE_LIST = ["AC Circuit Install", "Aluminum Wiring Repair", "Back Fed Disconnect", "Back Feeding Generator", "Ballast Replacement",
    "Bath Lighting Install", "Breaker Replacement", "Carbon Monoxide Detector Install", "Circuit Breaker Replacement", "Circuit Troubleshooting",
    "Dedicated Circuit Install", "Disconnects", "Electrical Troubleshooting", "Electrical Panel Install", "Electrical Safety Inspection",
    "Emergency Light Install", "Entrance/Monument Lighting", "Exit Light Install", "Fire/Flood Damage Rewire", "Furnace Circuit Install",
    "Generator Back Feed", "Generator Installation", "GFCI Outlet Install", "Heat/Vent/Light Install & Replacement",
    "Jacuzzi/Spa Circuit Install", "Light Fixture Install/Replacement", "Light Switch Install", "Light Timer Install", "Mobile Home Hook-Up",
    "Mobile Home Electrical Repair", "Outside Lighting Install/Replacement", "Outside Motion Light Install", "Outside Receptacle Install",
    "Parking Lot Lighting Install/Repair", "Receptacle Install/Replacement", "Receptacle for Wall-Mounted TV", "Recessed Lighting Install",
    "Security Lighting Install", "Smoke Detector Install", "Storm Damage Repair", "Water Heater Circuit Install"]
def service_list_html():
    return '<ul class="cols">' + "".join(f"<li>{s}</li>" for s in SERVICE_LIST) + "</ul>"

PAGES = []
def page(slug, title, desc, body_fn, schema=(), trail=None, og="montgomery-skyline", lastmod=TODAY, prio="0.8"):
    PAGES.append(dict(slug=slug, title=title, desc=desc, body=body_fn, schema=schema, trail=trail, og=og, lastmod=lastmod, prio=prio))

HOME = [("Home", "")]

# ---------- HOME ----------
page("", "Montgomery, AL Electrician | McGehee Electric LLC",
     "McGehee Electric LLC is a licensed master electrician in Montgomery, AL. Residential & commercial electrical service, panel upgrades and generators. Call (334) 273-5500.",
     lambda p: hero(p, "Montgomery&rsquo;s Licensed Master Electrician for Homes &amp; Businesses",
        "Residential and commercial electrical service across Montgomery and the River Region, backed by 25+ years of experience and three generations in the trade.") + TRUST + f'''
<section class="wrap split">
<div><h2>Why Choose Our Montgomery Electricians</h2>
<p>With over 25 years of experience, McGehee Electric has been providing high quality electrical services to residential and commercial clients in Montgomery, Alabama and the River Region. Our owner, Donald McGehee, is an Alabama licensed Master Electrician dedicated to exceptional workmanship and excellent customer service.</p>
<p>We&rsquo;re your trusted electrical contractor in Montgomery for safe installs, repairs and upgrades, with code-compliant work and transparent pricing. Every job that needs a permit gets one.</p>
<p><a class="more" href="{p}about-us/">Learn more about McGehee Electric</a></p></div>
<figure>{pic(p, "donald-mcgehee-master-electrician", "Donald McGehee, owner and Alabama Master Electrician, McGehee Electric LLC", "rounded")}<figcaption>Owner: Donald McGehee, Master Electrician</figcaption></figure>
</section>
<section class="wrap"><h2>Electrical Services</h2>{svc_cards(p)}</section>
<section class="wrap split rev">
<figure>{pic(p, "mcgehee-work-1", "McGehee Electric electrician working on a home exterior in Montgomery, AL", "rounded")}</figure>
<div><h2>Residential Electrician in Montgomery, AL</h2>
<p>From kitchen and bath remodels to emergency electrical service, we have you covered. Whether you need a simple panel upgrade or an entire house rewired, we&rsquo;re happy to help.</p>
<h2>Commercial Electrical Contractor</h2>
<p>If you have commercial or industrial wiring and electrical needs, our Montgomery electricians have the experience and skills to get the job done right. Call for a quote on jobs up to $50k and we&rsquo;ll take great care of your project.</p>
<h2>Aluminum Wiring &amp; Whole-Home Rewiring</h2>
<p>Old, faulty wiring is dangerous and costs you more in repairs every year. Contact us for an inspection and quote to upgrade your wiring and make your home or office safe.</p></div>
</section>
{review_block(p)}
{areas_block(p)}''', prio="1.0")

# ---------- ABOUT ----------
page("about-us/", "About McGehee Electric LLC | Montgomery Electricians Since 1945",
     "The McGehee name has been in Montgomery electrical contracting since 1945. Meet Donald McGehee, Alabama Master Electrician and owner of McGehee Electric LLC.",
     lambda p: hero(p, "About McGehee Electric", "Rest assured in our services: three generations of McGehee electricians serving Alabama.", small=True) + f'''
<section class="wrap split prose">
<div>
<h2>A Family Name in Electrical Contracting Since 1945</h2>
<p>The McGehee name has been associated with electrical contracting since 1945. Moody McGehee, with his brother-in-law Alec, started an electrical contracting business, and the original company has long been sold to an owner outside of the family. The McGehees have continued the profession with Moody&rsquo;s son, Robert, and his grandson, Donald.</p>
<p>McGehee Electric, LLC was established July 17, 2013. It continues onward from our first business, McGehee Electric Service, Inc., which operated from 1996 to mid-2013. McGehee Electric continues under Master Electrician Donald McGehee&rsquo;s ownership and supervision, providing Montgomery and the state of Alabama with professional, efficient work.</p>
<h2>Who We Work With</h2>
<p>Our customer base ranges from residential and commercial to industrial customers. Past and current customers include individuals, neighborhood associations, state and federal agencies, Southern Company, property management companies and others.</p>
<h2>Credentials</h2>
<ul><li>Alabama Master Electrician License #19547</li><li>Member, International Association of Electrical Inspectors (IAEI)</li><li>Fully licensed and insured in Alabama</li><li>Visa and Mastercard accepted</li></ul>
<p><a class="more" href="{p}residential-electrical-services/">View our services</a></p>
</div>
<figure>{pic(p, "donald-mcgehee-master-electrician", "Donald McGehee, Master Electrician and owner of McGehee Electric LLC", "rounded")}<figcaption>Owner: Donald McGehee &ndash; Master Electrician</figcaption></figure>
</section>{review_block(p)}''',
     schema=[{"@type": "AboutPage", "url": SITE + "about-us/", "mainEntity": {"@id": SITE + "#business"}}],
     trail=HOME + [("About Us", "about-us/")], og="donald-mcgehee-master-electrician", prio="0.7")

# ---------- RESIDENTIAL ----------
res_faq = [
    ("Do you replace old fuse boxes with breaker panels?", "Yes. Changing a fuse panel to a modern breaker panel eliminates screw-in fuses and is one of our most common jobs. We pull the permit and coordinate the inspection."),
    ("Do you handle aluminum wiring in older homes?", "Yes. We inspect and repair aluminum branch circuit wiring common in 1960s and 1970s homes, and can quote whole-home rewiring when that is the better option."),
    ("Are you licensed and insured?", "Yes. Owner Donald McGehee is an Alabama Master Electrician (License #19547), and the company is fully licensed and insured."),
    ("What forms of payment do you accept?", "We accept Visa and Mastercard."),
]
page("residential-electrical-services/", "Residential Electrician Montgomery, AL | Home Electrical Services",
     "Full-service residential electrician in Montgomery, AL. Panel upgrades, wiring repairs, outlets, lighting, ceiling fans and safety inspections. Licensed & insured. (334) 273-5500.",
     lambda p: hero(p, "Residential Electrical Services in Montgomery, AL", "Taking care of our neighbors with safe, code-compliant electrical work for every room of your home.", small=True) + f'''
<section class="wrap split prose">
<div>
<h2>Taking Care of Our Neighbors</h2>
<p>At McGehee Electric, LLC we take care to provide our customers with quality service personalized for their unique needs. We are available to take your call 24 hours a day, 7 days a week, and our staff is professional, courteous and efficient.</p>
<h2>Fuse Box to Breaker Panel Change-Out</h2>
<p>Tired of constantly replacing screw-in fuses? Changing your fuse panel to a breaker panel eliminates the hassle and makes your home safer. <a href="{p}electrical-panel-upgrades-montgomery-al/">Learn about panel upgrades</a> or call us for an estimate.</p>
<h2>Common Residential Projects</h2>
<ul>
<li>Panel upgrades and service changes (<a href="{p}electrical-panel-upgrades-montgomery-al/">details</a>)</li>
<li>Whole-home standby generators (<a href="{p}generator-installation-service-montgomery-al/">details</a>)</li>
<li>Aluminum wiring repair and rewiring (<a href="{p}aluminum-wiring-rewiring-montgomery-al/">details</a>)</li>
<li>GFCI outlets, dedicated circuits and 240V appliance circuits</li>
<li>Light fixtures, recessed lighting, ceiling fans and outdoor lighting</li>
<li>Smoke and carbon monoxide detectors</li>
<li>Storm, fire and flood damage repair</li>
<li>Electrical safety inspections</li>
</ul>
</div>
<figure>{pic(p, "residential-electrical-work", "Residential electrical service equipment installed by McGehee Electric on a brick home", "rounded")}</figure>
</section>
<section class="wrap"><h2>Our Residential Services</h2><p>We&rsquo;re proud to offer a wide range of comprehensive services to homeowners in our community:</p>{service_list_html()}</section>
<section class="wrap">{faq_html(res_faq)}</section>{areas_block(p)}''',
     schema=[service_schema("Residential Electrical Services", "residential-electrical-services/", "Residential electrical repair, installation and upgrades in Montgomery, AL."), faq_schema(res_faq)],
     trail=HOME + [("Residential Electrical Services", "residential-electrical-services/")], og="residential-electrical-work", prio="0.9")

# ---------- COMMERCIAL ----------
com_faq = [
    ("What size commercial jobs do you take on?", "We quote commercial and industrial electrical projects up to about $50,000 and handle service calls and repairs of any size."),
    ("Do you work with property managers and agencies?", "Yes. Past and current customers include property management companies, neighborhood associations, state and federal agencies and Southern Company."),
    ("Do you pull permits for commercial work?", "Yes. We handle permitting and inspections for every job that requires one."),
]
page("commercial-electrical-contractor/", "Commercial Electrical Contractor Montgomery, AL | McGehee Electric",
     "Commercial electrical contractor in Montgomery, AL. Commercial & industrial wiring, lighting, panels, parking lot lights and troubleshooting by a licensed master electrician.",
     lambda p: hero(p, "Commercial Electrical Contractor in Montgomery, AL", "Commercial and industrial wiring, lighting and service work, supervised by a licensed master electrician.", small=True) + f'''
<section class="wrap split prose">
<div>
<h2>Commercial Electrical Services for the River Region</h2>
<p>At McGehee Electric, LLC we provide quality service personalized for each customer&rsquo;s needs. Our commercial and industrial customers rely on us for permitted repairs, service upgrades and new circuits, with professional, courteous and efficient crews.</p>
<p>Work we regularly handle includes permit and repair, service upgrades, service changes and repairs, fuse panel replacement, new breaker panels, panel replacement, storm damage repair, troubleshooting, circuit installation, dedicated circuits, lighting and lighting repairs, wiring repairs and facility wiring.</p>
<h2>Who We Serve</h2>
<p>Retail and office spaces, property management companies, neighborhood associations, and state and federal agencies throughout Montgomery, Prattville, Wetumpka, Pike Road and Millbrook.</p>
</div>
<figure>{pic(p, "commercial-electrical-work", "Commercial electrical service and meter installation on a metal building in Montgomery, AL", "rounded")}</figure>
</section>
<section class="wrap"><h2>Our Commercial Electrical Services</h2><p>We&rsquo;re proud to offer a wide range of commercial contracting services:</p>{service_list_html()}</section>
<section class="wrap">{faq_html(com_faq)}</section>{areas_block(p)}''',
     schema=[service_schema("Commercial Electrical Contracting", "commercial-electrical-contractor/", "Commercial and industrial electrical contracting in Montgomery, AL."), faq_schema(com_faq)],
     trail=HOME + [("Commercial Electrical Contractor", "commercial-electrical-contractor/")], og="commercial-electrical-work", prio="0.9")

# ---------- PANEL UPGRADES ----------
panel_faq = [
    ("How much does an electrical panel upgrade cost in Montgomery, AL?", "Panel upgrades typically range from $1,200 to $3,500 depending on your current panel size, the capacity you're upgrading to, and the complexity of your home's wiring. We provide free, no-obligation estimates before any work begins."),
    ("How long does a panel upgrade take?", "Most residential panel upgrades are completed in one day. The power will be off for a portion of the workday while we make the swap."),
    ("Will I need to upgrade my meter or service entrance?", "In some cases, especially when upgrading from 100-amp to 200-amp service, we may need to coordinate with Alabama Power to upgrade your meter base or service drop. We manage this coordination for you."),
    ("Do I need a permit for a panel upgrade in Montgomery?", "Yes. A permit and inspection are required by the City of Montgomery for all panel replacements and upgrades. We pull the permit and schedule the inspection as part of our service."),
    ("Is a 200-amp panel enough for my home?", "For most modern homes, 200-amp service is sufficient. If you have an electric vehicle charger, a whole-home generator, a workshop, or a large HVAC system, we'll evaluate whether additional capacity or sub-panels are appropriate."),
]
page("electrical-panel-upgrades-montgomery-al/", "Electrical Panel Upgrade Montgomery, AL | Fuse Box Replacement",
     "Electrical panel upgrades in Montgomery, AL. Fuse box to breaker panel, 100A to 200A service, permits & inspection handled by a licensed master electrician. Free estimates.",
     lambda p: hero(p, "Electrical Panel Upgrades in Montgomery, AL", "Safe, permitted panel replacements and service upgrades, usually completed in a single day.", small=True) + f'''
<section class="wrap prose narrow">
<p>Is your home&rsquo;s electrical panel keeping up with your power demands? If your house was built more than 20 years ago, or you&rsquo;re seeing flickering lights, tripped breakers, or still relying on a fuse box, it may be time for an electrical panel upgrade. McGehee Electric LLC is Montgomery&rsquo;s trusted master electrician for safe, professional panel replacements and upgrades.</p>
<h2>Signs Your Electrical Panel Needs Upgrading</h2>
<ul>
<li><strong>Breakers that trip frequently</strong> &mdash; your panel can&rsquo;t handle your home&rsquo;s electrical load.</li>
<li><strong>Flickering or dimming lights</strong> &mdash; inconsistent power delivery often points to an overtaxed panel.</li>
<li><strong>A fuse box instead of a breaker panel</strong> &mdash; fuse boxes are outdated and can&rsquo;t safely handle modern demands.</li>
<li><strong>Burning smell or scorch marks near the panel</strong> &mdash; a serious fire hazard. Call us immediately.</li>
<li><strong>Panel feels warm to the touch</strong> &mdash; heat buildup inside a panel is a major warning sign.</li>
<li><strong>Your home is 25+ years old</strong> and hasn&rsquo;t had a panel upgrade.</li>
<li><strong>You&rsquo;re adding major appliances, an EV charger or an addition</strong> &mdash; new loads require capacity.</li>
</ul>
<h2>Safety Risks of an Outdated Electrical Panel</h2>
<p>An aging or undersized panel is more than an inconvenience. Electrical failures are among the leading causes of house fires in the United States, and certain older panels have documented histories of breakers that fail to trip during an overload or short circuit. Other risks include shock from faulty wiring, insurance problems from non-compliant systems, failed home inspections when selling, and damage to electronics from power fluctuations.</p>
<h2>What the Panel Upgrade Process Looks Like</h2>
<ol>
<li><strong>Free in-home assessment</strong> of your existing panel and electrical load.</li>
<li><strong>Permit and inspection coordination</strong> &mdash; we handle the paperwork.</li>
<li><strong>Panel removal and installation</strong> &mdash; most upgrades are completed in a single day.</li>
<li><strong>Testing and verification</strong> of every circuit before we leave.</li>
<li><strong>Final inspection sign-off</strong> by a city inspector.</li>
</ol>
<p>We upgrade panels to 100-amp, 150-amp or 200-amp service depending on your home&rsquo;s needs, and offer whole-home surge protection with any panel upgrade.</p>
<figure class="inline">{pic(p, "320-amp-service-repair", "Residential 320 amp meter base and service panels corrected by McGehee Electric", "rounded")}<figcaption>A residential service we corrected and rebuilt with a new meter base and two 200-amp main breaker panels.</figcaption></figure>
<h2>Why Choose a Master Electrician for Your Panel Upgrade</h2>
<p>A panel upgrade is not a DIY job. McGehee Electric is owned and operated by Donald McGehee, an Alabama Licensed Master Electrician (License #19547) with over 25 years of experience. You get code-compliant work that passes inspection, proper permitting, insurance coverage during the job, an honest diagnosis and a warranty on workmanship.</p>
</section>
<section class="wrap narrow">{faq_html(panel_faq)}</section>{areas_block(p)}''',
     schema=[service_schema("Electrical Panel Upgrade", "electrical-panel-upgrades-montgomery-al/", "Electrical panel replacement and service upgrades in Montgomery, AL."), faq_schema(panel_faq)],
     trail=HOME + [("Panel Upgrades", "electrical-panel-upgrades-montgomery-al/")], og="320-amp-service-repair", prio="0.9")

# ---------- GENERATORS ----------
gen_faq = [
    ("How much does a whole-home generator cost in Montgomery, AL?", "Installed costs for standby generators typically range from $4,000 to $12,000 or more depending on generator size, fuel type, and electrical panel requirements. We provide free, detailed estimates so you know exactly what to expect."),
    ("Do I need a permit to install a generator?", "Yes. Generator installations require an electrical permit and, in most cases, a gas permit. McGehee Electric handles all permitting on your behalf."),
    ("How long does a generator last?", "With proper maintenance, a quality standby generator can last 20 to 30 years. Annual service is the key to long generator life."),
    ("Can a generator power my whole house?", "Yes, if sized correctly. We calculate your home's total electrical load to recommend a generator that can power everything you need, or help you prioritize circuits for a more economical option."),
    ("Is a standby generator better than a portable generator?", "For most homeowners, yes. Standby generators start automatically, run on a permanent fuel supply and need no setup. Portable generators require manual operation, gasoline storage and produce carbon monoxide that makes them unsafe indoors."),
]
page("generator-installation-service-montgomery-al/", "Generator Installation Montgomery, AL | Whole-Home Standby Generators",
     "Whole-home standby generator installation and service in Montgomery, AL. Generac, Kohler & Briggs & Stratton. Transfer switches, permits, maintenance. Free estimates.",
     lambda p: hero(p, "Generator Installation &amp; Service in Montgomery, AL", "Keep your power on automatically through storms and extended outages.", small=True) + f'''
<section class="wrap prose narrow">
<p>Power outages in central Alabama are a fact of life. From summer thunderstorms and tropical systems to ice storms that knock out power for days, Montgomery homeowners and businesses know the frustration and real danger of being without electricity. A whole-home standby generator from McGehee Electric LLC keeps your power on automatically, no matter what the weather brings.</p>
<h2>Benefits of a Whole-Home Standby Generator</h2>
<ul>
<li><strong>Automatic operation</strong> &mdash; it senses an outage and starts itself, even when you&rsquo;re away.</li>
<li><strong>Whole-house power</strong> &mdash; run HVAC, refrigerator, medical equipment, sump pump and lights.</li>
<li><strong>Natural gas or propane fuel</strong> &mdash; no gas cans and no running out mid-outage.</li>
<li><strong>Peace of mind for medical needs</strong> &mdash; oxygen equipment, refrigerated medication and mobility devices.</li>
<li><strong>Home protection</strong> &mdash; keep sump pumps, HVAC and security systems running.</li>
<li><strong>Increased home value</strong> &mdash; a permanent generator is a real selling point.</li>
</ul>
<h2>Generator Sizes and Fuel Options</h2>
<ul>
<li><strong>7&ndash;12 kW</strong> &mdash; essential circuits (HVAC, refrigerator, lights, outlets).</li>
<li><strong>13&ndash;20 kW</strong> &mdash; most or all of a typical 2,000&ndash;3,000 sq ft home, including central AC.</li>
<li><strong>22&ndash;48 kW</strong> &mdash; larger homes, electric water heaters or ranges, outbuildings and workshops.</li>
</ul>
<p><strong>Natural gas</strong> connects to your existing gas line. <strong>Liquid propane</strong> suits homes without natural gas and uses an on-site tank. During your free estimate we calculate your load and recommend the right size.</p>
<h2>Our Installation Process</h2>
<ol>
<li>Free consultation and load calculation</li>
<li>Site selection that meets manufacturer and code clearances</li>
<li>Electrical and gas permits, plus Alagasco coordination if a meter upgrade is needed</li>
<li>Automatic transfer switch installation and wiring to code</li>
<li>Gas or propane connection</li>
<li>Full load test, transfer verification and a walkthrough of your new system</li>
</ol>
<p>Most residential installations take one to two days; permitting can add time depending on the city&rsquo;s schedule.</p>
<h2>Maintenance and Service</h2>
<p>A generator that isn&rsquo;t maintained won&rsquo;t start when you need it. We offer annual tune-ups (oil, filters, spark plugs, battery and load testing), transfer switch inspections, exercise-cycle verification and emergency diagnostics and repair.</p>
<h2>Brands We Install and Service</h2>
<p>We install and service Generac, Kohler and Briggs &amp; Stratton, and can maintain most other brands.</p>
</section>
<section class="wrap narrow">{faq_html(gen_faq)}</section>{areas_block(p)}''',
     schema=[service_schema("Standby Generator Installation", "generator-installation-service-montgomery-al/", "Whole-home standby generator installation and maintenance in Montgomery, AL."), faq_schema(gen_faq)],
     trail=HOME + [("Generator Installation", "generator-installation-service-montgomery-al/")], prio="0.9")

# ---------- ALUMINUM WIRING ----------
al_faq = [
    ("How do I know if my home has aluminum wiring?", "Homes built or added onto in the mid-1960s through the 1970s are the most likely to have aluminum branch circuit wiring. The cable jacket is often stamped 'AL' or 'Aluminum', and the bare conductors look silver rather than copper. We can confirm it during an inspection."),
    ("Is aluminum wiring dangerous?", "The main risk is at connections: outlets, switches and splices can loosen and overheat over time. Warm cover plates, flickering lights or a burning smell are warning signs that deserve a prompt inspection."),
    ("Do I have to rewire the whole house?", "Not always. Depending on condition, connections can be repaired with methods approved for aluminum conductors, or circuits can be replaced. We'll give you an honest assessment and a quote for each option."),
]
page("aluminum-wiring-rewiring-montgomery-al/", "Aluminum Wiring Repair & House Rewiring Montgomery, AL",
     "Aluminum wiring inspection, repair and whole-home rewiring in Montgomery, AL. Make older homes safer with a licensed master electrician. Call (334) 273-5500.",
     lambda p: hero(p, "Aluminum Wiring Repair &amp; Whole-Home Rewiring in Montgomery, AL", "Old, faulty wiring is dangerous and costly. Get an inspection and an honest plan to make your home safe.", small=True) + f'''
<section class="wrap split prose">
<div>
<p>Old, faulty wiring is dangerous and can cost you more in repairs every year. Many Montgomery homes built in the 1960s and 1970s have aluminum branch circuit wiring, and the oldest homes may still have knob-and-tube or ungrounded two-prong circuits. McGehee Electric inspects, repairs and replaces outdated wiring so your home or office is safe and up to code.</p>
<h2>Warning Signs of Wiring Problems</h2>
<ul>
<li>Outlet or switch cover plates that feel warm</li>
<li>Flickering or dimming lights</li>
<li>A burning plastic smell near outlets, switches or the panel</li>
<li>Outlets or circuits that stop working intermittently</li>
<li>Two-prong ungrounded outlets throughout the house</li>
<li>Missing GFCI protection in kitchens, baths, garages and outdoors</li>
</ul>
<h2>Our Approach</h2>
<p>We start with an electrical safety inspection, then recommend the right fix: repairing aluminum connections with approved methods, replacing problem circuits, or rewiring the home. Fire and flood damage rewiring is also part of our work. Every job that needs a permit gets one.</p>
</div>
<figure>{pic(p, "outlet", "Outlet box with exposed wiring during an electrical repair", "rounded")}</figure>
</section>
<section class="wrap narrow">{faq_html(al_faq)}</section>{areas_block(p)}''',
     schema=[service_schema("Aluminum Wiring Repair and Rewiring", "aluminum-wiring-rewiring-montgomery-al/", "Aluminum wiring remediation and whole-home rewiring in Montgomery, AL."), faq_schema(al_faq)],
     trail=HOME + [("Aluminum Wiring & Rewiring", "aluminum-wiring-rewiring-montgomery-al/")], og="outlet", prio="0.8")

# ---------- LOCATIONS ----------
MONT_BODY = '''<p>When you need a reliable electrician in Montgomery, Alabama, McGehee Electric LLC is the name your neighbors trust. Owned and operated by Donald McGehee, a licensed Alabama Master Electrician with over 25 years of experience, we&rsquo;ve kept homes and businesses in the River Region powered safely since 2013.</p>
<p>From simple outlet repairs to complete panel upgrades and generator installations, no job is too large or too small. We serve homeowners throughout the Montgomery metro with honest pricing, quality workmanship and the professionalism you expect from a master electrician.</p>
<h2>Residential Electrical Services in Montgomery</h2>
<ul>
<li><a href="{p}electrical-panel-upgrades-montgomery-al/">Electrical panel upgrades and replacements</a> &mdash; 100-amp to 200-amp service, permits and inspections handled.</li>
<li><a href="{p}generator-installation-service-montgomery-al/">Whole-home generator installation</a> &mdash; Generac, Kohler and other leading brands.</li>
<li><a href="{p}aluminum-wiring-rewiring-montgomery-al/">Aluminum wiring remediation</a> for 1960s and 1970s homes.</li>
<li>Outlet and switch installation and repair, including GFCI, USB and 240V outlets.</li>
<li>Ceiling fans, light fixtures, recessed and exterior lighting.</li>
<li>Whole-home surge protection and Level 2 EV charger installation.</li>
<li>Hard-wired smoke and carbon monoxide detectors.</li>
<li>Electrical inspections for buyers and homeowners.</li>
</ul>
<h2>Neighborhoods We Serve in Montgomery</h2>
<p>Based at 2916 Brevard Ave, we serve all of Montgomery, including East Montgomery (Taylor Road, Vaughn Road and the Eastern Boulevard corridor), South Montgomery (Cloverdale, the Garden District and the Bell Road area), West Montgomery (West Boulevard and Norman Bridge Road) and North Montgomery (Atlanta Highway, Ann Street and Carmichael Road). Not sure if we cover your street? Call {phone} &mdash; chances are we do.</p>
<h2>Why Montgomery Homeowners Choose McGehee Electric</h2>
<ul>
<li><strong>Master electrician on every job</strong> &mdash; Donald McGehee personally oversees the work.</li>
<li><strong>25+ years of local experience</strong> with Montgomery&rsquo;s homes and building codes.</li>
<li><strong>Alabama licensed and insured</strong> (License #19547).</li>
<li><strong>Honest, upfront pricing</strong> with clear estimates before work starts.</li>
<li><strong>We pull our own permits.</strong></li>
<li><strong>Visa and Mastercard accepted.</strong></li>
</ul>
<h2>Common Electrical Issues in Montgomery Homes</h2>
<p>Older homes here, particularly those built in the 1960s through the 1980s, often have outdated 60-amp or 100-amp panels, aluminum branch wiring, ungrounded two-prong outlets, missing GFCI protection, knob-and-tube wiring in the oldest houses, and undersized wiring to sheds and detached garages. If your home has any of these, call for an inspection and an honest assessment.</p>
<h2>Local Credentials</h2>
<p>McGehee Electric is locally owned and rooted in the Montgomery community. Donald McGehee is a member of the International Association of Electrical Inspectors and holds an Alabama Master Electrician license.</p>'''

PRATT_BODY = '''<p>Looking for a trusted electrician in Prattville, Alabama? McGehee Electric LLC brings the same master electrician quality that Montgomery homeowners have relied on for over 25 years. We&rsquo;re a short drive from our Montgomery base and serve Prattville residents and businesses with safe, code-compliant work and honest pricing.</p>
<h2>Electrical Services in Prattville</h2>
<ul>
<li><a href="{p}electrical-panel-upgrades-montgomery-al/">Electrical panel upgrades</a> &mdash; many Prattville homes are due; we handle permits and inspections.</li>
<li><a href="{p}generator-installation-service-montgomery-al/">Standby generator installation</a> &mdash; Autauga County sees its share of severe weather.</li>
<li>Outlet and switch installation and repair: GFCI, USB, 240V circuits.</li>
<li>Ceiling fans, recessed and outdoor lighting.</li>
<li><a href="{p}aluminum-wiring-rewiring-montgomery-al/">Aluminum wiring remediation</a>.</li>
<li>Whole-home surge protection and Level 2 EV chargers.</li>
<li>Smoke and carbon monoxide detectors.</li>
<li>Electrical inspections and code-compliance reviews.</li>
<li><a href="{p}commercial-electrical-contractor/">Commercial electrical service</a> for Prattville businesses and retail spaces.</li>
</ul>
<h2>Prattville Areas We Serve</h2>
<p>We serve homeowners and businesses throughout Prattville, including the Cobblestone area along Highway 82, the Redland Road and Highway 14 West corridors, Legends at Bridgewater and nearby subdivisions, the Prattville Country Club area, downtown Prattville and Main Street businesses, Autaugaville and rural Autauga County, plus Millbrook and north Elmore County.</p>
<h2>What Prattville Homeowners Should Know</h2>
<p>Prattville has seen major residential growth over the past 20&ndash;30 years. Newer homes are usually well equipped, but older homes in and around historic downtown may have aging panels and wiring that wasn&rsquo;t designed for central AC, electric ranges, EV chargers and today&rsquo;s appliances running at once. We also see homes missing GFCI protection and outbuildings with undersized or deteriorated wiring. A simple inspection can catch these problems before they become costly or dangerous.</p>
<h2>Why Choose McGehee Electric in Prattville</h2>
<ul>
<li><strong>Licensed master electrician</strong> &mdash; Donald McGehee, License #19547.</li>
<li><strong>25+ years in the River Region</strong>, including Autauga County.</li>
<li><strong>Fully licensed and insured</strong> in Alabama.</li>
<li><strong>Permit-ready</strong> for Autauga County and the City of Prattville.</li>
<li><strong>Clear, itemized estimates</strong> with no hidden fees.</li>
<li><strong>Visa and Mastercard accepted.</strong></li>
</ul>'''

def town_body(town, county, blurb):
    return f'''<p>Need a dependable electrician in {town}, Alabama? McGehee Electric LLC serves {town} and {county} from our base in Montgomery, with every job performed or supervised by Donald McGehee, an Alabama Master Electrician (License #19547) with over 25 years of experience.</p>
<p>{blurb}</p>
<h2>Electrical Services in {town}</h2>
<ul>
<li><a href="{{p}}electrical-panel-upgrades-montgomery-al/">Panel upgrades</a> and fuse box to breaker panel change-outs</li>
<li><a href="{{p}}generator-installation-service-montgomery-al/">Whole-home standby generators</a> and transfer switches</li>
<li><a href="{{p}}aluminum-wiring-rewiring-montgomery-al/">Aluminum wiring repair and rewiring</a></li>
<li>Outlets, switches, GFCI protection and dedicated appliance circuits</li>
<li>Light fixtures, ceiling fans, recessed, security and outdoor lighting</li>
<li>Smoke and carbon monoxide detectors</li>
<li>Storm damage repair and electrical troubleshooting</li>
<li>Mobile home hook-ups and repairs</li>
<li><a href="{{p}}commercial-electrical-contractor/">Commercial electrical work</a> for local businesses</li>
</ul>
<h2>Why {town} Customers Call McGehee Electric</h2>
<ul>
<li><strong>A master electrician on the job</strong>, not a handyman.</li>
<li><strong>Permits handled</strong> for every job that requires one.</li>
<li><strong>Clear estimates</strong> before work begins.</li>
<li><strong>Licensed and insured</strong> in Alabama, with three generations of McGehee electricians behind the name.</li>
</ul>'''

LOC_DATA = [
    ("Montgomery", "electrician-montgomery-al/", "Montgomery County",
     "Electrician in Montgomery, AL | Licensed Master Electrician",
     "Trusted electrician in Montgomery, AL. Residential & commercial service, panel upgrades, generators & rewiring by a licensed master electrician. 25+ years. (334) 273-5500.",
     MONT_BODY, "1.0"),
    ("Prattville", "electrician-prattville-al/", "Autauga County",
     "Electrician in Prattville, AL | McGehee Electric LLC",
     "Need an electrician in Prattville, AL? McGehee Electric serves Prattville and Autauga County with residential & commercial electrical service. Call (334) 273-5500.",
     PRATT_BODY, "0.8"),
    ("Wetumpka", "electrician-wetumpka-al/", "Elmore County",
     "Electrician in Wetumpka, AL | McGehee Electric LLC",
     "Licensed master electrician serving Wetumpka, AL and Elmore County. Panel upgrades, generators, wiring repair and lighting. Free estimates: (334) 273-5500.",
     town_body("Wetumpka", "Elmore County", "Wetumpka mixes historic homes near the Coosa River and downtown with newer subdivisions and lake properties. Older houses often need panel and wiring updates, while rural and lakeside properties benefit from standby generators and properly sized feeders to shops, docks and outbuildings."), "0.7"),
    ("Pike Road", "electrician-pike-road-al/", "the Pike Road area",
     "Electrician in Pike Road, AL | McGehee Electric LLC",
     "Electrician serving Pike Road, AL. Generators, EV chargers, panel upgrades, lighting and electrical repair by a licensed master electrician. Call (334) 273-5500.",
     town_body("Pike Road", "the surrounding area east of Montgomery", "Pike Road is one of the fastest-growing communities in the River Region. Many homes are newer, so the work we see most is adding capacity: standby generators, Level 2 EV chargers, dedicated circuits for shops and outdoor kitchens, landscape and security lighting, and whole-home surge protection."), "0.7"),
    ("Millbrook", "electrician-millbrook-al/", "Elmore County",
     "Electrician in Millbrook, AL | McGehee Electric LLC",
     "Electrician serving Millbrook, AL and Elmore County. Electrical repair, panel upgrades, generators and rewiring by a licensed master electrician. (334) 273-5500.",
     town_body("Millbrook", "Elmore County", "Millbrook sits just north of Montgomery along I-65, with a mix of established neighborhoods and newer homes. We help Millbrook homeowners with panel upgrades in older houses, storm damage repair, generator installs and everyday repairs like outlets, lighting and troubleshooting."), "0.7"),
]
for town, slug, county, title, desc, body, prio in LOC_DATA:
    def mk(p, town=town, slug=slug, body=body):
        b = body.replace("{p}", p).replace("{phone}", f'<a href="tel:{BIZ["tel"]}">{BIZ["phone"]}</a>')
        return hero(p, f"Electrician in {town}, AL", f"Residential and commercial electrical service in {town} from a licensed master electrician.", small=True) + \
            f'<section class="wrap prose narrow">{b}</section>' + (review_block(p) if town == "Montgomery" else "") + \
            f'<section class="wrap"><h2>Our Services</h2>{svc_cards(p)}</section>' + areas_block(p, slug)
    page(slug, title, desc, mk,
         schema=[{"@type": "Service", "name": f"Electrician in {town}, AL", "serviceType": "Electrician",
                  "provider": {"@id": SITE + "#business"}, "areaServed": {"@type": "City", "name": f"{town}, AL"}, "url": SITE + slug}],
         trail=HOME + [(f"Electrician in {town}, AL", slug)], prio=prio)

# ---------- BLOG ----------
POSTS = [
    ("electrical-fire-repairs", "Electrical Fire Repairs", "2018-05-01", "electrical-fire-repair",
     "A loose utility neutral sent current through a cable box grounding conductor and started a fire. Here's what we repaired and why bonding matters.",
     '''<p>When the utility has a loose connection on the &ldquo;neutral&rdquo; conductor, its unbalanced current can flow on other conductors, like you, or the one going to the cable box! This cable box burned up from a high current flow on the grounding conductor termination inside the cable box. A fire resulted from overloading the grounding conductor at the cable utility box. It is a requirement for it to be bonded to the neutral at the service equipment. The bonding screw between the neutral bar in the electrical panel and the panel&rsquo;s metal can was also burned off.</p>
<p>Lots of repairs were required when this property was reconnected to power. The quote was:</p>
<blockquote><p>&ldquo;Furnish all labor and material to complete the following: Permit and repair. Remove the existing service equipment, install a new service entrance cable, meter-base, the main breaker-panel outside and main lug-panel inside (remove the fuse panel and install a breaker panel). Remove the improper wiring, reconnect the original circuits and label them. Install receptacle outlets as required for the minimums of an existing dwelling (1-120 Volt smoke detector outlet, new receptacle outlets (each room must have at least 2 receptacles), AFCI/GFCI protection on circuits as required and replace the damaged or improper receptacles.&rdquo;</p></blockquote>
<p>As a little extra for the customer, I installed LED lamps on the outside lights! Call me for a quote!</p>'''),
    ("junction-box-help", "Junction Box Help?", "2018-05-01", "junction-box-service",
     "Why a large junction box was needed to splice service entrance conductors on a permitted meter base and panel replacement in Montgomery.",
     '''<p>A WWC (work with contractor) release from the City of Montgomery to the utility provider was required to have the power restored after this permitted meter base/panel replacement.</p>
<p>The large junction box was needed to splice the service entrance conductors because the existing meter base did not meet the minimum working height of 24&rdquo;. The conduit did go all the way to the transformer. We removed a tree and vines. Tree roots are in front of this underground service entrance. Most of the time the utility will splice their conductors underground, but there was not much room to dig because of the finishes.</p>
<p>Look for a finished picture of this service in a future post.</p>'''),
    ("you-need-a-professional-electrical-contractor", "You Need a Professional Electrical Contractor", "2018-05-01", "320-amp-service-repair",
     "Good-looking work with serious issues: a 320 amp residential service in Montgomery County that had to be corrected by a licensed contractor.",
     '''<p>Good looking work! Too bad it has serious issues. This 320 amp residential service was done in Montgomery County, where there is no requirement for an inspection. The service entrance conductors and load side conductors feeding the residence are in this trough together. There were many other issues with the work on this property that needed attention.</p>
<p>The utility provider was the authority having jurisdiction over this installation. The underground lineman (especially when he did the job himself) is no replacement for an electrical contractor and inspector.</p>
<p>We installed a new meter base and two 200 amp main breaker panels, and reconnected the existing feeders to the sub-panels.</p>'''),
]
def blog_index(p):
    items = "".join(f'''<li class="post-card"><a href="{p}{s}/">{pic(p, im, t)}</a><div><h2><a href="{p}{s}/">{t}</a></h2><p class="meta"><time datetime="{d}">May 1, 2018</time> &middot; Donald McGehee</p><p>{ex}</p><a class="more" href="{p}{s}/">Read more</a></div></li>''' for s, t, d, im, ex, _ in POSTS)
    return hero(p, "Electrical Tips &amp; Project Stories", "Real jobs from around Montgomery, explained by a master electrician.", small=True) + f'<section class="wrap"><ul class="posts">{items}</ul></section>'
page("blog/", "Electrical Blog | Montgomery Electrician Tips | McGehee Electric",
     "Project stories and electrical safety tips from McGehee Electric, a licensed master electrician in Montgomery, AL.",
     blog_index, schema=[{"@type": "Blog", "url": SITE + "blog/", "name": "McGehee Electric Blog"}],
     trail=HOME + [("Blog", "blog/")], prio="0.5")
for s, t, d, im, ex, content in POSTS:
    def mk(p, t=t, d=d, im=im, content=content):
        return f'''<article class="wrap prose narrow post">
<h1>{t}</h1><p class="meta"><time datetime="{d}">May 1, 2018</time> &middot; Donald McGehee, Master Electrician</p>
<figure>{pic(p, im, t + " – McGehee Electric project in Montgomery, AL", "rounded", eager=True)}</figure>
{content}
<p><a class="more" href="{p}blog/">Back to the blog</a></p>
</article>'''
    page(s + "/", f"{t} | McGehee Electric Blog", ex, mk,
         schema=[{"@type": "BlogPosting", "headline": t, "datePublished": d, "dateModified": d, "description": ex,
                  "image": SITE + f"images/{im}.jpg", "author": {"@type": "Person", "name": "Donald McGehee"},
                  "publisher": {"@id": SITE + "#business"}, "mainEntityOfPage": SITE + s + "/"}],
         trail=HOME + [("Blog", "blog/"), (t, s + "/")], og=im, lastmod=d, prio="0.4")

# ---------- REVIEWS ----------
def reviews_page(p):
    cards = "".join(review_card(*r) for r in REVIEWS)
    return hero(p, "McGehee Electric Reviews", f"Rated {RATING} out of 5 by {RATING_COUNT} customers on Google.", small=True) + f'''
<section class="wrap"><p class="rating-sum"><span class="stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span> <strong>{RATING} out of 5</strong> &middot; {RATING_COUNT} Google reviews. Every review below is copied word for word from our Google Business Profile.</p>
<div class="quotes">{cards}</div>
<p><a class="btn btn-accent" href="{MAPS_REVIEWS}" target="_blank" rel="noopener">See all reviews or leave one on Google</a></p></section>'''
page("reviews/", "McGehee Electric Reviews | 4.7 Stars on Google | Montgomery, AL",
     "Read what Montgomery customers say about McGehee Electric LLC: 4.7 out of 5 stars from 24 Google reviews for our licensed master electrician.",
     reviews_page, trail=HOME + [("Reviews", "reviews/")], prio="0.7")

# ---------- CONTACT ----------
def contact(p):
    note = '<p class="notice">This is a preview site. The form is turned off until launch; please call or email.</p>' if STAGING else ""
    return hero(p, "Contact McGehee Electric", "Call, email or send a request and we&rsquo;ll respond within 24 hours.", small=True) + f'''
<section class="wrap split">
<div class="prose">
<h2>Get in Touch</h2>
<p>Please contact us with any questions or requests about our services. We will do our best to respond within 24 hours.</p>
<ul class="contact-list">
<li><strong>Phone:</strong> <a href="tel:{BIZ['tel']}">{BIZ['phone']}</a></li>
<li><strong>Email:</strong> <a href="mailto:{BIZ['email']}">{BIZ['email']}</a></li>
<li><strong>Address:</strong> {BIZ['street']}, {BIZ['city']}, {BIZ['region']} {BIZ['zip']}</li>
<li><strong>Hours:</strong> Monday&ndash;Friday 7:30 AM &ndash; 5:30 PM, Saturday 9:00 AM &ndash; 12:00 PM, Sunday closed</li>
</ul>
<p><a class="btn btn-accent" href="{BIZ['maps']}" target="_blank" rel="noopener">Get Directions</a></p>
</div>
<form class="form" action="{p}contact.php" method="post">
<h2>Request a Free Estimate</h2>{note}
<label>Name<input name="name" autocomplete="name" required></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
<label>Email<input name="email" type="email" autocomplete="email"></label>
<label>City<input name="city" autocomplete="address-level2" placeholder="Montgomery"></label>
<label>How can we help?<textarea name="message" rows="5" required></textarea></label>
<label class="hp" aria-hidden="true">Leave blank<input name="website" tabindex="-1" autocomplete="off"></label>
<button class="btn btn-accent" type="submit">Send Request</button>
</form>
</section>'''
page("contact-us/", "Contact McGehee Electric | Montgomery, AL Electrician | (334) 273-5500",
     "Contact McGehee Electric LLC at (334) 273-5500 or mcgeheeelectric@aol.com. 2916 Brevard Ave, Montgomery, AL 36109. Request a free electrical estimate.",
     contact, schema=[{"@type": "ContactPage", "url": SITE + "contact-us/", "mainEntity": {"@id": SITE + "#business"}}],
     trail=HOME + [("Contact Us", "contact-us/")], prio="0.8")

# ---------- write ----------
def build():
    if os.path.exists(DIST): shutil.rmtree(DIST)
    os.makedirs(DIST)
    for pg in PAGES:
        depth = pg["slug"].count("/")
        p = "../" * depth
        out = os.path.join(DIST, pg["slug"], "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w") as f:
            f.write(layout(p, pg["slug"], pg["title"], pg["desc"], pg["body"](p), pg["schema"], pg["trail"], pg["og"]))
    # 404 uses absolute-from-folder relative links can't be known; use root-relative to staging base via <base>
    p404 = layout("", "404", "Page Not Found | McGehee Electric", "The page you requested could not be found.",
                  f'<section class="wrap prose narrow"><h1>Page not found</h1><p>Sorry, that page doesn&rsquo;t exist. Try our <a href="./">home page</a>, <a href="residential-electrical-services/">services</a>, or call <a href="tel:{BIZ["tel"]}">{BIZ["phone"]}</a>.</p></section>')
    p404 = p404.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
    p404 = p404.replace("<head>\n", "<head>\n<base href=\"__BASE__\">\n", 1)
    with open(os.path.join(DIST, "404.html"), "w") as f: f.write(p404)
    # sitemap
    urls = "".join(f"<url><loc>{SITE}{pg['slug']}</loc><lastmod>{pg['lastmod']}</lastmod><priority>{pg['prio']}</priority></url>\n" for pg in PAGES)
    with open(os.path.join(DIST, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    with open(os.path.join(DIST, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nDisallow: /contact.php\n\nSitemap: {SITE}sitemap.xml\n")
    for sub in ("css", "js"):
        shutil.copytree(os.path.join(ROOT, "static", sub), os.path.join(DIST, sub))
    for fn in ("favicon.svg", "contact.php", ".htaccess"):
        shutil.copy(os.path.join(ROOT, "static", fn), os.path.join(DIST, fn))
    print(f"built {len(PAGES)} pages")

if __name__ == "__main__":
    build()
