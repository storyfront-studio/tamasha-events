# Builds the multi-page Tamasha Events preview. Run: python tools/build.py
import json, time
from pathlib import Path
from html import escape as e

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://storyfront-studio.github.io/tamasha-events/"
WA = "254717660161"
PHONE = "0717 660 161"
V = str(int(time.time()))
meta = json.load(open(ROOT / "assets/img/meta.json"))

def img(k, alt, cls="", sizes="(max-width:700px) 50vw, 33vw", eager=False):
    m = meta.get(k, {"w": 960, "h": 960})
    return (f'<img class="{cls}" src="assets/img/{k}-960.webp" srcset="assets/img/{k}-480.webp 480w, assets/img/{k}-960.webp 960w" '
            f'sizes="{sizes}" width="{m["w"]}" height="{m["h"]}" alt="{e(alt)}" {"" if eager else "loading=lazy decoding=async"}>')

WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7a10.7 10.7 0 0 1-5.5-1.5l-.4-.2-3.9 1 1-3.8-.3-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.5 6.5 0 0 0 1.4 3.4 14.8 14.8 0 0 0 5.7 5c2.1.9 2.9 1 4 .8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c0-.2-.3-.3-.6-.4z"/></svg>'
WA_HELLO = "https://wa.me/" + WA + "?text=Hello%20Tamasha%20Events%2C%20I%27d%20like%20to%20book%20a%20date."

SERVICES = [
    ("weddings", "Weddings", "w01", "Garden, tent and reception set-ups dressed in florals, drapes and gold: from the aisle to the high table.", "Wedding",
     ["Aisle, arch and high-table styling", "Florals, draping and centrepieces", "Tent, chairs, linen and lighting"]),
    ("ruracio", "Ruracio & Koito", "r01", "Traditional ceremonies done in style, with welcome boards, kiondo centrepieces and seating for 200+ guests.", "Ruracio",
     ["Custom welcome boards", "Traditional décor: kiondo, pampas, kitenge runners", "Tents and catering for big family gatherings"]),
    ("birthdays", "Birthdays & Baby Showers", "b01", "Balloon garlands, themed backdrops and tables your guests will want to photograph.", "Birthday",
     ["Themed backdrops and balloon garlands", "Kids' themes, milestone birthdays, showers", "Picnic set-ups for small celebrations"]),
    ("catering", "Outside Catering", "c01", "Pilau, biryani, nyama and more, served hot from chafing dishes by uniformed staff.", "Catering",
     ["Buffet or served", "Menus for 30 to 300+ guests", "Serving ware and uniformed staff"]),
    ("tents", "Tents, Chairs & Décor Hire", "w08", "B-line and clear-top tents, gold chiavari chairs, linen, centrepieces and draping.", "Tents & décor",
     ["B-line and clear-top tents", "Gold and white chiavari chairs", "Linen, napkins, charger plates, glassware"]),
    ("corporate", "Corporate & Graduations", "w06", "Meetings, launches and graduation parties set up and catered, anywhere around Nakuru.", "Corporate",
     ["Meeting and conference set-ups", "Graduation parties", "Catering and décor in one booking"]),
]
EVENTS = ["Wedding", "Ruracio", "Koito", "Birthday", "Baby shower", "Bridal shower", "Graduation", "Corporate", "Picnic", "Other"]
EXTRAS = ["Tent", "Décor & styling", "Outside catering", "Chairs & tables", "Backdrop & balloons", "Portable toilets"]
FILMS = [("pax150", "150-guest restaurant set-up"), ("ruracio", "Where tradition meets luxury"), ("garden", "Something about garden weddings"),
         ("tent", "B-line tent set-up, Nakuru"), ("wedding", "Pink garden aisle"), ("catering", "Outside catering, served hot")]
GAL_ALT = {"weddings": "Wedding set-up by Tamasha Events", "ruracio": "Ruracio set-up by Tamasha Events",
           "birthdays": "Birthday and baby shower décor by Tamasha Events", "catering": "Outside catering by Tamasha Events"}
CATS = [("all", "All"), ("weddings", "Weddings"), ("ruracio", "Ruracio"), ("birthdays", "Birthdays & showers"), ("catering", "Catering")]
NAV = [("index.html", "Home"), ("services.html", "Services"), ("gallery.html", "Gallery"), ("films.html", "Films"), ("catering.html", "Catering")]

def add_btn(ev, label="Add to my event", cls=""):
    return f'<button class="add {cls}" type="button" data-ev="{e(ev)}" aria-pressed="false"><span class="plus">+</span><span class="lbl">{e(label)}</span></button>'

def svc_card(i, s, full=False):
    k, t, im, p, chip, pts = s
    extra = ('<ul class="ticks sm">' + "".join(f"<li>{e(x)}</li>" for x in pts) + "</ul>") if full else ""
    return f'''<article class="svc reveal" id="{k}" style="--d:{(i%3)*80}ms">
  <div class="svc-img">{img(im, t, sizes="(max-width:700px) 100vw, 33vw")}</div>
  <div class="svc-body"><h3>{e(t)}</h3><p>{e(p)}</p>{extra}{add_btn(chip)}</div>
</article>'''

def gallery(keys=None):
    order = keys or ([k for k in meta if k.startswith("w")][:10] + [k for k in meta if k[0] == "r"] + [k for k in meta if k[0] == "b"] +
                     [k for k in meta if k[0] == "c"] + [k for k in meta if k.startswith("w")][10:])
    return "\n".join(f'<button class="g-item" data-cat="{meta[k]["cat"]}" data-full="assets/img/{k}-960.webp" aria-label="Open photo">'
                     f'{img(k, GAL_ALT[meta[k]["cat"]], sizes="(max-width:700px) 50vw, 25vw")}</button>' for k in order)

def films(items):
    return "\n".join(f'''<figure class="film reveal" style="--d:{(i%2)*80}ms"><button class="film-btn" data-src="assets/vid/{k}.mp4" aria-label="Play: {e(t)}">
  <img src="assets/img/poster-{k}-540.webp" alt="{e(t)}" loading="lazy" decoding="async"><span class="play" aria-hidden="true"></span></button>
  <figcaption>{e(t)}</figcaption></figure>''' for i, (k, t) in enumerate(items))

def hero(page_img, eyebrow, h1, lede, ctas, home=False, pos="60% 40%"):
    srcset = (f"assets/img/{page_img}-900.webp 900w, assets/img/{page_img}-1600.webp 1600w" + (f", assets/img/{page_img}-2200.webp 2200w" if page_img == "hero" else ""))
    proof = '<ul class="proof"><li><b>★ 5.0</b> on Google</li><li><b>200+</b> guest set-ups</li><li><b>One-stop</b> tents, décor & food</li></ul>' if home else ""
    return f'''<section class="hero{' hero-home' if home else ' hero-page'}">
  <picture class="hero-ph"><img src="assets/img/{page_img}-1600.webp" srcset="{srcset}" sizes="100vw" alt="" fetchpriority="high" style="object-position:{pos}"></picture>
  <div class="wrap hero-in"><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p class="lede">{lede}</p>
  <div class="ctas">{ctas}</div>{proof}</div>
</section>'''

CTA_PLAN = '<a class="btn btn-primary" href="plan.html">Plan your event</a>'
CTA_WA = f'<a class="btn btn-ghost" href="{WA_HELLO}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a>'

def cta_band(title="Ready to plan your day?", text="Tell us your date and what you need. We'll reply on WhatsApp with ideas and a quote."):
    return f'''<section class="cta-band"><div class="wrap cta-in reveal"><div><h2>{title}</h2><p>{text}</p></div>
  <div class="ctas">{CTA_PLAN}<a class="btn btn-ghost" href="{WA_HELLO}" target="_blank" rel="noopener">{WA_SVG}WhatsApp {PHONE}</a></div></div></section>'''

def page(fname, title, desc, body, hero_img):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == fname else ""}>{t}</a>' for h, t in NAV)
    url = BASE + ("" if fname == "index.html" else fname)
    pre = f"assets/img/{hero_img}-1600.webp"
    html = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#5E0A1F">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta property="og:title" content="Tamasha Events · Your vision, our creative touch">
<meta property="og:description" content="Weddings, ruracio, birthdays, tents, décor and outside catering in Nakuru. Plan your event on WhatsApp.">
<meta property="og:image" content="{BASE}assets/img/og-card.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}assets/img/og-card.jpg">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="assets/img/favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="{pre}">
<link rel="stylesheet" href="assets/css/style.css?v={V}">
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="wrap hdr-in">
  <a class="brand" href="index.html" aria-label="Tamasha Events home"><img src="assets/img/logo-sm.png" alt="Tamasha Events" width="210" height="83"></a>
  <nav class="nav" id="nav" aria-label="Main">{nav}<a href="plan.html" class="nav-cta"{" aria-current=page" if fname == "plan.html" else ""}>Plan your event <b class="count" hidden>0</b></a></nav>
  <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span></button>
</div></header>
<main id="main">
{body}
</main>
<footer class="ftr"><div class="wrap ftr-in">
  <div><img src="assets/img/logo-sm.png" alt="Tamasha Events" width="210" height="83" class="ftr-logo"><p class="tag">Your vision ♥ our creative touch</p></div>
  <div><h4>Pages</h4><p>{"<br>".join(f'<a href="{h}">{t}</a>' for h, t in NAV)}<br><a href="plan.html">Plan your event</a></p></div>
  <div><h4>Contact</h4><p><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp {PHONE}</a><br><a href="tel:+{WA}">Call {PHONE}</a><br>Nakuru and its surroundings</p></div>
  <div><h4>Follow</h4><p><a href="https://www.instagram.com/tamasha_events032/" target="_blank" rel="noopener">Instagram</a><br><a href="https://www.tiktok.com/@tamashaeventscateringnkr" target="_blank" rel="noopener">TikTok</a></p></div>
</div><p class="credit">Website preview by <a href="https://storyfront-studio.github.io/" target="_blank" rel="noopener">Storyfront</a></p></footer>
<a class="wa-float" href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="Chat with Tamasha on WhatsApp">{WA_SVG}</a>
<div class="lb" id="lb" hidden><button class="lb-x" aria-label="Close">×</button><button class="lb-p" aria-label="Previous">‹</button><img alt=""><button class="lb-n" aria-label="Next">›</button></div>
<div class="toast" id="toast" role="status"></div>
<script>window.TAMASHA={{wa:"{WA}"}};</script>
<script src="assets/js/main.js?v={V}" defer></script>
</body></html>'''
    (ROOT / fname).write_text(html, encoding="utf-8")

# ---------------- pages
home = hero("hero", "Events · Décor · Catering · Nakuru", "Your vision,<br><em>our creative touch.</em>",
            "Weddings, ruracio, birthdays and baby showers, styled, tented and catered by one team, so you can simply enjoy the day.",
            CTA_PLAN + CTA_WA, home=True) + f'''
<section class="sec services"><div class="wrap">
  <header class="sec-hd reveal"><p class="eyebrow">What we do</p><h2>Everything your celebration needs, <em>under one tent</em></h2>
  <p>Tap <b>Add to my event</b> on anything you need, and we'll gather it into one WhatsApp message when you're ready.</p></header>
  <div class="svc-grid">{"".join(svc_card(i, s) for i, s in enumerate(SERVICES[:3]))}</div>
  <p class="more reveal"><a class="btn btn-ghost-dark" href="services.html">See all services</a></p>
</div></section>
<section class="band"><div class="wrap band-in">
  <div class="band-ph reveal">{img("tent-wide", "Clear-top tent set for a 200-guest ruracio in Nakuru", sizes="(max-width:800px) 100vw, 50vw")}</div>
  <div class="band-tx reveal"><p class="eyebrow">How it works</p><h2>From first message to <em>last dance</em></h2>
  <ol class="steps"><li><b>Tell us your date</b><span>Event, guest count and where it is. Nakuru and its surroundings.</span></li>
  <li><b>We design your set-up</b><span>Theme, colours, tent, décor and menu, matched to your budget.</span></li>
  <li><b>We set up, serve and clear</b><span>Our team handles the day so you and your guests just celebrate.</span></li></ol>
  {CTA_PLAN}</div>
</div></section>
<section class="sec"><div class="wrap">
  <header class="sec-hd reveal"><p class="eyebrow">Our work</p><h2>A peek at our <em>set-ups</em></h2></header>
  <div class="g-grid">{gallery(["w01","b01","r02","w04","c02","w05","b02","r06"])}</div>
  <p class="more reveal"><a class="btn btn-ghost-dark" href="gallery.html">View the full gallery</a></p>
</div></section>
<section class="sec films"><div class="wrap">
  <header class="sec-hd reveal"><p class="eyebrow">Films</p><h2>See it <em>come to life</em></h2></header>
  <div class="film-grid">{films(FILMS[:2])}</div>
  <p class="more reveal"><a class="btn btn-ghost-gold" href="films.html">Watch all films</a></p>
</div></section>
<section class="sec reviews"><div class="wrap rev-in reveal">
  <p class="stars" aria-label="5 out of 5 stars">★★★★★</p><h2>Rated <em>5.0</em> on Google</h2>
  <p>Families across Nakuru trust Tamasha with their biggest days. Read what they say, then add your own after your event.</p>
  <a class="btn btn-ghost-gold" href="https://www.google.com/search?q=Tamasha+Events+Nakuru" target="_blank" rel="noopener">Read our Google reviews</a>
</div></section>
{cta_band()}'''
page("index.html", "Tamasha Events · Weddings, Ruracio, Décor & Catering in Nakuru",
     f"Tamasha Events, Nakuru: weddings, ruracio, birthdays and baby showers, tents and décor hire, and outside catering. WhatsApp {PHONE}.", home, "hero")

svc = hero("hero-w08", "Our services", "One team for <em>every part</em> of your day",
           "Tents, décor, catering and styling for weddings, ruracio, birthdays and corporate events around Nakuru.", CTA_PLAN + CTA_WA) + f'''
<section class="sec services"><div class="wrap">
  <header class="sec-hd reveal"><p class="eyebrow">Choose what you need</p><h2>Build your event, <em>piece by piece</em></h2>
  <p>Add anything below to your event plan. Your picks are waiting on the <a href="plan.html">Plan your event</a> page.</p></header>
  <div class="svc-grid">{"".join(svc_card(i, s, full=True) for i, s in enumerate(SERVICES))}</div>
</div></section>
<section class="band"><div class="wrap band-in">
  <div class="band-ph reveal">{img("r02", "Ruracio set-up with orange florals and gold chairs", sizes="(max-width:800px) 100vw, 50vw")}</div>
  <div class="band-tx reveal"><p class="eyebrow">Why Tamasha</p><h2>No juggling <em>five vendors</em></h2>
  <ul class="ticks"><li>Tent, décor, chairs and food from one team, on one quote</li><li>Set-ups for intimate 20-guest parties up to 200+ guest ceremonies</li>
  <li>We set up early, serve on the day and clear when you're done</li><li>Nakuru, Bahati, Lanet, Njoro and the surroundings</li></ul>
  {CTA_PLAN}</div>
</div></section>
{cta_band()}'''
page("services.html", "Services · Tamasha Events Nakuru", "Weddings, ruracio, birthdays, corporate events, tents, décor hire and outside catering in Nakuru.", svc, "hero-w08")

gal = hero("hero-w02", "Gallery", "Set-ups we're <em>proud of</em>",
           "Real weddings, ruracio ceremonies, birthdays and buffets we've styled and served across Nakuru.", CTA_PLAN, pos="50% 45%") + f'''
<section class="sec gallery"><div class="wrap">
  <div class="chips" role="tablist">{"".join(f'<button class="chip{" on" if k=="all" else ""}" data-f="{k}" role="tab" aria-selected="{"true" if k=="all" else "false"}">{t}</button>' for k,t in CATS)}</div>
  <div class="g-grid" id="g-grid">{gallery()}</div>
</div></section>
{cta_band("Love a set-up you see?", "Send us the look you like and your date, and we'll recreate it for your day.")}'''
page("gallery.html", "Gallery · Tamasha Events Nakuru", "Photos of weddings, ruracio, birthdays and catering by Tamasha Events in Nakuru.", gal, "hero-w02")

fil = hero("hero-r06", "Films", "See it <em>come to life</em>",
           "Short films from our set-ups. Tap any film to play, sound on for the full feel.", CTA_PLAN, pos="50% 50%") + f'''
<section class="sec films"><div class="wrap">
  <div class="film-grid">{films(FILMS)}</div>
</div></section>
{cta_band()}'''
page("films.html", "Films · Tamasha Events Nakuru", "Watch set-ups by Tamasha Events: weddings, ruracio, tents and catering in Nakuru.", fil, "hero-r06")

cat = hero("hero-c01", "Outside catering", "Food your guests will <em>talk about</em>",
           "From ruracio feasts to wedding buffets, served hot from gold chafing dishes by uniformed staff.",
           add_btn("Catering", "Add catering to my event", "btn btn-primary add-solid") + CTA_WA, pos="50% 55%") + f'''
<section class="sec catering"><div class="wrap cat-in">
  <div class="cat-tx reveal"><p class="eyebrow">Our kitchen</p><h2>Big flavour, <em>beautifully served</em></h2>
  <p>Pilau, biryani, nyama, chicken, fresh salads and fruit: menus built around your guests and your budget.</p>
  <ul class="ticks"><li>Menus for 30 to 300+ guests</li><li>Buffet or served, with all serving ware</li><li>Combine with your tent and décor for one easy booking</li></ul>
  {CTA_PLAN}</div>
  <div class="cat-ph reveal">{img("c02","Pilau garnished for a buffet",cls="c-a",sizes="(max-width:800px) 60vw, 25vw")}{img("c03","Roast meats in a gold chafing dish",cls="c-b",sizes="(max-width:800px) 40vw, 20vw")}{img("c05","Biryani and vegetables at a buffet",cls="c-c",sizes="(max-width:800px) 40vw, 20vw")}</div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
  <header class="sec-hd reveal"><p class="eyebrow">From our buffets</p><h2>A taste of <em>the table</em></h2></header>
  <div class="g-grid">{gallery([k for k in meta if k[0]=="c"])}</div>
</div></section>
<section class="sec films"><div class="wrap"><div class="film-grid one">{films([FILMS[5]])}</div></div></section>
{cta_band("Hungry guests coming?", "Tell us your date and guest count, and we'll send a menu and quote on WhatsApp.")}'''
page("catering.html", "Outside Catering · Tamasha Events Nakuru", "Outside catering in Nakuru for weddings, ruracio, birthdays and corporate events.", cat, "hero-c01")

plan = hero("hero-w03", "Plan your event", "Tell us about <em>your day</em>",
            "Fill in what you know. It all goes to Tamasha on WhatsApp as one tidy message, and we'll reply with ideas and a quote.", CTA_WA, pos="50% 45%") + f'''
<section class="sec plan"><div class="wrap plan-in">
  <div class="plan-tx reveal"><p class="eyebrow">How we reply</p><h2>Ideas and a quote, <em>fast</em></h2>
  <ul class="ticks"><li>We confirm your date is free</li><li>We suggest a set-up for your theme and guest count</li><li>You get a clear quote on WhatsApp</li></ul>
  <div class="plan-card"><img src="assets/img/logo-sm.png" alt="" width="210" height="83"><p>{WA_SVG}<a href="https://wa.me/{WA}" target="_blank" rel="noopener">{PHONE}</a></p><p>Nakuru & surroundings</p></div></div>
  <form class="form reveal" id="plan-form" novalidate>
    <fieldset><legend>What are you celebrating?</legend><div class="pick" id="ev-pick">{"".join(f'<label><input type="checkbox" name="ev" value="{e(x)}"><span>{e(x)}</span></label>' for x in EVENTS)}</div></fieldset>
    <div class="row"><label>Date<input type="date" name="date" id="f-date"></label><label>Guests (approx.)<input type="number" name="guests" min="5" max="2000" step="5" placeholder="e.g. 150"></label></div>
    <label>Venue or area<input type="text" name="venue" placeholder="e.g. home in Lanet, garden in Bahati"></label>
    <fieldset><legend>What do you need?</legend><div class="pick" id="ex-pick">{"".join(f'<label><input type="checkbox" name="ex" value="{e(t)}"><span>{e(t)}</span></label>' for t in EXTRAS)}</div></fieldset>
    <label>Theme or colours<input type="text" name="theme" placeholder="e.g. emerald and gold, Minnie Mouse"></label>
    <div class="row"><label>Your name<input type="text" name="name" autocomplete="name" required></label><label>Anything else?<input type="text" name="notes" placeholder="Budget, timings, questions"></label></div>
    <p class="err" id="f-err" hidden>Please add your name and what you're celebrating.</p>
    <button class="btn btn-primary btn-wide" type="submit">{WA_SVG}Send to Tamasha on WhatsApp</button>
  </form>
</div></section>'''
page("plan.html", "Plan Your Event · Tamasha Events Nakuru", "Plan your wedding, ruracio, birthday or corporate event with Tamasha Events and send it straight to WhatsApp.", plan, "hero-w03")
print("built 6 pages")
