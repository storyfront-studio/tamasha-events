# Builds index.html for the Tamasha Events preview. Run: python tools/build.py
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

SERVICES = [
    ("weddings", "Weddings", "w01", "Garden, tent and reception set-ups dressed in florals, drapes and gold: from the aisle to the high table.", "Wedding"),
    ("ruracio", "Ruracio & Koito", "r01", "Traditional ceremonies done in style, with welcome boards, kiondo centrepieces and seating for 200+ guests.", "Ruracio"),
    ("birthdays", "Birthdays & Baby Showers", "b01", "Balloon garlands, themed backdrops and tables your guests will want to photograph.", "Birthday"),
    ("catering", "Outside Catering", "c01", "Pilau, biryani, nyama and more, served hot from chafing dishes by uniformed staff.", "Catering"),
    ("tents", "Tents, Chairs & Décor Hire", "w08", "B-line and clear-top tents, gold chiavari chairs, linen, centrepieces and draping.", "Tents & décor"),
    ("corporate", "Corporate & Graduations", "w06", "Meetings, launches and graduation parties set up and catered, anywhere around Nakuru.", "Corporate"),
]
EVENTS = ["Wedding", "Ruracio", "Koito", "Birthday", "Baby shower", "Bridal shower", "Graduation", "Corporate", "Picnic", "Other"]
EXTRAS = [("tent", "Tent"), ("decor", "Décor & styling"), ("catering", "Outside catering"), ("chairs", "Chairs & tables"),
          ("backdrop", "Backdrop & balloons"), ("toilets", "Portable toilets")]
FILMS = [("pax150", "150-guest restaurant set-up"), ("ruracio", "Where tradition meets luxury"), ("garden", "Something about garden weddings"),
         ("tent", "B-line tent set-up, Nakuru"), ("wedding", "Pink garden aisle"), ("catering", "Outside catering, served hot")]
GAL_ALT = {"weddings": "Wedding set-up by Tamasha Events", "ruracio": "Ruracio set-up by Tamasha Events",
           "birthdays": "Birthday and baby shower décor by Tamasha Events", "catering": "Outside catering by Tamasha Events"}
CATS = [("all", "All"), ("weddings", "Weddings"), ("ruracio", "Ruracio"), ("birthdays", "Birthdays & showers"), ("catering", "Catering")]

def svc_cards():
    out = []
    for i, (k, t, im, p, chip) in enumerate(SERVICES):
        out.append(f'''<article class="svc reveal" style="--d:{i*70}ms">
  <div class="svc-img">{img(im, t, sizes="(max-width:700px) 100vw, 33vw")}</div>
  <div class="svc-body"><h3>{e(t)}</h3><p>{e(p)}</p>
  <button class="add" type="button" data-ev="{e(chip)}" aria-pressed="false"><span class="plus">+</span><span class="lbl">Add to my event</span></button></div>
</article>''')
    return "\n".join(out)

def gallery():
    order = [k for k in meta if k.startswith("w")][:10] + [k for k in meta if k.startswith("r")] + [k for k in meta if k.startswith("b")] + \
            [k for k in meta if k.startswith("c")] + [k for k in meta if k.startswith("w")][10:]
    out = []
    for k in order:
        c = meta[k]["cat"]
        out.append(f'<button class="g-item" data-cat="{c}" data-full="assets/img/{k}-960.webp" aria-label="Open photo">{img(k, GAL_ALT[c], sizes="(max-width:700px) 50vw, 25vw")}</button>')
    return "\n".join(out)

def films():
    return "\n".join(f'''<figure class="film reveal" style="--d:{i*60}ms"><button class="film-btn" data-src="assets/vid/{k}.mp4" aria-label="Play: {e(t)}">
  <img src="assets/img/poster-{k}-540.webp" alt="{e(t)}" loading="lazy" decoding="async"><span class="play" aria-hidden="true"></span></button>
  <figcaption>{e(t)}</figcaption></figure>''' for i, (k, t) in enumerate(FILMS))

WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7a10.7 10.7 0 0 1-5.5-1.5l-.4-.2-3.9 1 1-3.8-.3-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.5 6.5 0 0 0 1.4 3.4 14.8 14.8 0 0 0 5.7 5c2.1.9 2.9 1 4 .8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c0-.2-.3-.3-.6-.4z"/></svg>'

html = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tamasha Events · Weddings, Ruracio, Décor & Catering in Nakuru</title>
<meta name="description" content="Tamasha Events, Nakuru: weddings, ruracio, birthdays and baby showers, tents and décor hire, and outside catering. Your vision, our creative touch. WhatsApp {PHONE}.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#5E0A1F">
<meta property="og:type" content="website"><meta property="og:url" content="{BASE}">
<meta property="og:title" content="Tamasha Events · Your vision, our creative touch">
<meta property="og:description" content="Weddings, ruracio, birthdays, tents, décor and outside catering in Nakuru. Plan your event on WhatsApp.">
<meta property="og:image" content="{BASE}assets/img/og-card.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}assets/img/og-card.jpg">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="assets/img/favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="assets/img/hero-1600.webp" imagesrcset="assets/img/hero-900.webp 900w, assets/img/hero-1600.webp 1600w, assets/img/hero-2200.webp 2200w" imagesizes="100vw">
<link rel="stylesheet" href="assets/css/style.css?v={V}">
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="hdr" id="top"><div class="wrap hdr-in">
  <a class="brand" href="#top" aria-label="Tamasha Events home"><img src="assets/img/logo-sm.png" alt="Tamasha Events" width="210" height="83"></a>
  <nav class="nav" id="nav" aria-label="Main"><a href="#services">Services</a><a href="#gallery">Gallery</a><a href="#films">Films</a><a href="#catering">Catering</a><a href="#plan" class="nav-cta">Plan your event <b class="count" hidden>0</b></a></nav>
  <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span></button>
</div></header>

<main id="main">
<section class="hero">
  <picture class="hero-ph"><img src="assets/img/hero-1600.webp" srcset="assets/img/hero-900.webp 900w, assets/img/hero-1600.webp 1600w, assets/img/hero-2200.webp 2200w" sizes="100vw" alt="White tent wedding reception with tall white floral centrepieces, set up by Tamasha Events" fetchpriority="high"></picture>
  <div class="wrap hero-in">
    <p class="eyebrow">Events · Décor · Catering · Nakuru</p>
    <h1>Your vision,<br><em>our creative touch.</em></h1>
    <p class="lede">Weddings, ruracio, birthdays and baby showers, styled, tented and catered by one team, so you can simply enjoy the day.</p>
    <div class="ctas"><a class="btn btn-primary" href="#plan">Plan your event</a><a class="btn btn-ghost" href="https://wa.me/{WA}?text={'Hello%20Tamasha%20Events%2C%20I%27d%20like%20to%20book%20a%20date.'}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a></div>
    <ul class="proof"><li><b>★ 5.0</b> on Google</li><li><b>200+</b> guest set-ups</li><li><b>One-stop</b> tents, décor & food</li></ul>
  </div>
</section>

<section class="sec services" id="services"><div class="wrap">
  <header class="sec-hd reveal"><p class="eyebrow">What we do</p><h2>Everything your celebration needs, <em>under one tent</em></h2>
  <p>Pick what you're planning and tap <b>Add to my event</b>. We'll put it all into one WhatsApp message for you.</p></header>
  <div class="svc-grid">{svc_cards()}</div>
</div></section>

<section class="band"><div class="wrap band-in">
  <div class="band-ph reveal">{img("tent-wide", "Clear-top tent set for a 200-guest ruracio in Nakuru", sizes="(max-width:800px) 100vw, 50vw")}</div>
  <div class="band-tx reveal"><p class="eyebrow">How it works</p><h2>From first message to <em>last dance</em></h2>
  <ol class="steps"><li><b>Tell us your date</b><span>Event, guest count and where it is. Nakuru and its surroundings.</span></li>
  <li><b>We design your set-up</b><span>Theme, colours, tent, décor and menu, matched to your budget.</span></li>
  <li><b>We set up, serve and clear</b><span>Our team handles the day so you and your guests just celebrate.</span></li></ol>
  <a class="btn btn-primary" href="#plan">Start planning</a></div>
</div></section>

<section class="sec gallery" id="gallery"><div class="wrap">
  <header class="sec-hd reveal"><p class="eyebrow">Our work</p><h2>Set-ups we're <em>proud of</em></h2></header>
  <div class="chips" role="tablist">{"".join(f'<button class="chip{" on" if k=="all" else ""}" data-f="{k}" role="tab" aria-selected="{"true" if k=="all" else "false"}">{t}</button>' for k,t in CATS)}</div>
  <div class="g-grid" id="g-grid">{gallery()}</div>
</div></section>

<section class="sec films" id="films"><div class="wrap">
  <header class="sec-hd reveal"><p class="eyebrow">Films</p><h2>See it <em>come to life</em></h2><p>Tap a film to play. Sound on for the full feel.</p></header>
  <div class="film-grid">{films()}</div>
</div></section>

<section class="sec catering" id="catering"><div class="wrap cat-in">
  <div class="cat-tx reveal"><p class="eyebrow">Outside catering</p><h2>Food your guests will <em>talk about</em></h2>
  <p>From ruracio feasts to wedding buffets, our kitchen brings pilau, biryani, nyama, fresh salads and fruit, served hot from gold chafing dishes by uniformed staff.</p>
  <ul class="ticks"><li>Menus for 30 to 300+ guests</li><li>Buffet or served, with all serving ware</li><li>Combine with your tent and décor for one easy booking</li></ul>
  <button class="btn btn-primary add add-solid" type="button" data-ev="Catering" aria-pressed="false"><span class="plus">+</span><span class="lbl">Add catering to my event</span></button></div>
  <div class="cat-ph reveal">{img("c01","Food served at an event by Tamasha Events",cls="c-a",sizes="(max-width:800px) 60vw, 25vw")}{img("c02","Pilau garnished for a buffet",cls="c-b",sizes="(max-width:800px) 40vw, 20vw")}{img("c03","Roast meats in a gold chafing dish",cls="c-c",sizes="(max-width:800px) 40vw, 20vw")}</div>
</div></section>

<section class="sec plan" id="plan"><div class="wrap plan-in">
  <div class="plan-tx reveal"><p class="eyebrow">Plan your event</p><h2>Tell us about <em>your day</em></h2>
  <p>Fill in what you know. It all goes to Tamasha on WhatsApp as one tidy message, and we'll reply with ideas and a quote.</p>
  <div class="plan-card"><img src="assets/img/logo-sm.png" alt="" width="210" height="83"><p>{WA_SVG}<a href="tel:+{WA}">{PHONE}</a></p><p>Nakuru & surroundings</p></div></div>
  <form class="form reveal" id="plan-form" novalidate>
    <fieldset><legend>What are you celebrating?</legend><div class="pick" id="ev-pick">{"".join(f'<label><input type="checkbox" name="ev" value="{e(x)}"><span>{e(x)}</span></label>' for x in EVENTS)}</div></fieldset>
    <div class="row"><label>Date<input type="date" name="date" id="f-date"></label><label>Guests (approx.)<input type="number" name="guests" min="5" max="2000" step="5" placeholder="e.g. 150"></label></div>
    <label>Venue or area<input type="text" name="venue" placeholder="e.g. home in Lanet, garden in Bahati"></label>
    <fieldset><legend>What do you need?</legend><div class="pick" id="ex-pick">{"".join(f'<label><input type="checkbox" name="ex" value="{e(t)}"><span>{e(t)}</span></label>' for k,t in EXTRAS)}</div></fieldset>
    <label>Theme or colours<input type="text" name="theme" placeholder="e.g. emerald and gold, Minnie Mouse"></label>
    <div class="row"><label>Your name<input type="text" name="name" autocomplete="name" required></label><label>Anything else?<input type="text" name="notes" placeholder="Budget, timings, questions"></label></div>
    <p class="err" id="f-err" hidden>Please add your name and what you're celebrating.</p>
    <button class="btn btn-primary btn-wide" type="submit">{WA_SVG}Send to Tamasha on WhatsApp</button>
  </form>
</div></section>

<section class="sec reviews"><div class="wrap rev-in reveal">
  <p class="stars" aria-label="5 out of 5 stars">★★★★★</p><h2>Rated <em>5.0</em> on Google</h2>
  <p>Families across Nakuru trust Tamasha with their biggest days. Read what they say, then add your own after your event.</p>
  <a class="btn btn-ghost-dark" href="https://www.google.com/search?q=Tamasha+Events+Nakuru" target="_blank" rel="noopener">Read our Google reviews</a>
</div></section>
</main>

<footer class="ftr"><div class="wrap ftr-in">
  <div><img src="assets/img/logo-sm.png" alt="Tamasha Events" width="210" height="83" class="ftr-logo"><p class="tag">Your vision ♥ our creative touch</p></div>
  <div><h4>Contact</h4><p><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp {PHONE}</a><br><a href="tel:+{WA}">Call {PHONE}</a><br>Nakuru and its surroundings</p></div>
  <div><h4>Follow</h4><p><a href="https://www.instagram.com/tamasha_events032/" target="_blank" rel="noopener">Instagram</a><br><a href="https://www.tiktok.com/@tamashaeventscateringnkr" target="_blank" rel="noopener">TikTok</a></p></div>
  <div><h4>Services</h4><p>Weddings · Ruracio · Koito<br>Birthdays · Baby showers<br>Tents & décor · Catering</p></div>
</div><p class="credit">Website preview by <a href="https://storyfront-studio.github.io/" target="_blank" rel="noopener">Storyfront</a></p></footer>

<a class="wa-float" href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="Chat with Tamasha on WhatsApp">{WA_SVG}</a>
<div class="lb" id="lb" hidden><button class="lb-x" aria-label="Close">×</button><button class="lb-p" aria-label="Previous">‹</button><img alt=""><button class="lb-n" aria-label="Next">›</button></div>
<div class="toast" id="toast" role="status"></div>
<script>window.TAMASHA={{wa:"{WA}"}};</script>
<script src="assets/js/main.js?v={V}" defer></script>
</body></html>'''
(ROOT / "index.html").write_text(html, encoding="utf-8")
print("built", len(html))
