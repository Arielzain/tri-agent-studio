"""Writes the static pages of the Tri Agent Studio website into ../site. Plain Python, no packages.  python -B src/build.py
To add a contact address: fill EMAIL. To move the site: change BASE. To add a film: add it to FILMS."""
import html, os, pathlib, sys
BASE = "https://arielzain.github.io/tri-agent-studio/"; REPO = "https://github.com/Arielzain/tri-agent-studio"; EMAIL = ""; UPDATED = "26 December 2026"
ROOT = pathlib.Path(__file__).resolve().parent.parent; OUT = ROOT / ("docs" if (ROOT / "docs").is_dir() else "site"); IMG = OUT / "assets/img"
CH = {"ort": "https://www.youtube.com/channel/UCilT2R08dZOt1jqCULf6zeQ", "imt": "https://www.youtube.com/channel/UCjp3vkW_t3VkN-FHCYHorJw", "fox": "https://www.youtube.com/channel/UCV6pEf-s8cE9GcLKSHssv2g"}
NAV = [("one-rule-town/", "One Rule Town"), ("in-my-town/", "In My Town"), ("foxys-forest/", "Foxy’s Forest"), ("about/", "About"), ("contact/", "Contact")]
MARK = '<svg viewBox="0 0 22 28" aria-hidden="true"><path fill="#e0b35c" d="M0 6h6v22H0z"/><path fill="#ff8a2b" d="M8 0h6v28H8z"/><path fill="#ffd966" d="M16 6h6v22h-6z"/></svg>'

def pic(name, alt, sizes, cls="", eager=False):
    ws = sorted(int(p.stem.rsplit("-", 1)[1]) for p in IMG.glob(name + "-[0-9]*.webp"))
    from struct import unpack
    b = (IMG / f"{name}-{ws[0]}.webp").read_bytes(); assert b[12:16] == b"VP8 ", name; w, h = (x & 0x3fff for x in unpack("<HH", b[26:30]))
    if name == "ort-house": cls = (cls + " low").strip()          # keep the people and the sign in the crop
    ss = ", ".join(f"{{r}}assets/img/{name}-{x}.webp {x}w" for x in ws)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img {f"class={chr(34)}{cls}{chr(34)} " if cls else ""}src="{{r}}assets/img/{name}-{ws[1]}.webp" srcset="{ss}" sizes="{sizes}" width="{w}" height="{h}" alt="{html.escape(alt)}" {load}>'

def page(path, title, desc, body, world="", index=True):
    r = "../" * path.count("/") if path != "404" else BASE.split("github.io")[1]
    cur = lambda p: ' aria-current="page"' if p == path else ""
    nav = "".join(f'<li><a href="{r}{p}"{cur(p)}>{n}</a></li>' for p, n in NAV); home = r or "./"
    url = BASE + ("" if path == "404" else path)
    doc = f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self'; style-src 'self'; font-src 'self'; script-src 'self'; connect-src 'self'; manifest-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{f'<link rel="canonical" href="{url}">' if index else '<meta name="robots" content="noindex">'}
<meta name="theme-color" content="#0b0d10">
<meta property="og:type" content="website"><meta property="og:site_name" content="Tri Agent Studio">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/share.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Three film frames beside the words Three Worlds. Infinite Stories.">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}assets/icon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{r}assets/icon-180.png">
<link rel="preload" href="{r}assets/fonts/archivo-latin-wdth.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/site.css">
<script src="{r}assets/site.js" defer></script>
</head>
<body{f' class="w-{world}"' if world else ''}>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
<a class="brand" href="{home}">{MARK}Tri Agent Studio</a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
<nav class="menu" id="menu" aria-label="Main"><ul class="nav">{nav}</ul></nav>
</header>
<main id="main" tabindex="-1">
{body.replace("{r}", r).strip()}
</main>
<footer class="foot">
<div><a class="brand" href="{home}">{MARK}Tri Agent Studio</a><p>Original animated short films.</p></div>
<ul><li><a href="{r}one-rule-town/">One Rule Town</a></li><li><a href="{r}in-my-town/">In My Town</a></li><li><a href="{r}foxys-forest/">Foxy’s Forest</a></li></ul>
<ul><li><a href="{r}about/">About</a></li><li><a href="{r}contact/">Contact</a></li></ul>
<ul><li><a href="{r}privacy/">Privacy policy</a></li><li><a href="{r}terms/">Terms of service</a></li><li><a href="{r}terms/#rights">Report a rights problem</a></li></ul>
<p class="legal">© 2026 Tri Agent Studio. All rights reserved. An independent studio, not affiliated with or endorsed by YouTube, Google, GitHub or any other company named here. Their names and marks belong to their owners.</p>
</footer>
</body>
</html>
'''
    f = OUT / ("404.html" if path == "404" else path + "index.html"); f.parent.mkdir(parents=True, exist_ok=True); f.write_text(doc, encoding="utf-8", newline="\n")

yt = lambda i: f"https://www.youtube.com/watch?v={i}"
FILMS = {
 "dog": ("My Dog Led Me to a House I’d Never Seen", "One Rule Town", "ZGSYUt1Qazc", "Milo finds a leash with his own name on it and an address that isn’t his. The dog knows the way.",
   [("ort-walk", "A corgi leads Milo and his dad down a street at night"), ("ort-sign", "Milo and the dog beside a sign that reads Town rule: dogs choose"), ("ort-doorway", "An older man stands in the lit doorway of the house")]),
 "hide": ("The Worst Hiding Spot Ever", "In My Town", "zLGFf87RT88", "Chonk is hiding behind a tree that is thinner than he is. Bix has been hiding for three days. Nobody told him the game was over.",
   [("imt-tree", "Chonk stands behind a thin tree trunk with his arms out like branches"), ("imt-sandwich", "Leaves fall as Chonk keeps pretending to be a tree"), ("imt-bin", "Dot opens a bin and Bix pops out")]),
 "cake": ("Who Stole the Mayor’s Cake?", "In My Town", "U8gfRD3GKhk", "Dot questions the whole town about a missing cake. Everyone looks guilty. The answer has been behind the mayor the entire time.",
   [("imt-bag", "Dot points at a sack labelled Not Cake while Fizz winks"), ("imt-fork", "Bix brushes his teeth with a fork"), ("imt-accuse", "Mayor Plop accuses the crowd in front of the town hall")])}
def film(k, tag=True):
    t, ch, i, d, ps = FILMS[k]
    s = "".join(pic(n, a, "(max-width: 60rem) 32vw, 18vw", "reveal" + ("" if j == 0 else f" d{j}")) for j, (n, a) in enumerate(ps))
    return f'<article class="film"><div class="strip">{s}</div><div><h3>{t}</h3><p class="dim">{d}</p><div class="row"><a class="btn quiet" href="{yt(i)}">Watch on YouTube</a></div></div></article>'

def world(k, href, name, line, img, alt, eager):
    return f'<a class="world w-{k}" href="{{r}}{href}"><div class="pic">{pic(img, alt, "(max-width: 44rem) 92vw, 31vw", "", eager)}</div><div class="world-name"><strong>{name}</strong></div><small>{line}</small></a>'

page("", "Tri Agent Studio: three worlds, infinite stories", "An animation studio making original short films for three YouTube channels: One Rule Town, In My Town and Foxy’s Forest.", f'''
<section class="hero">
<div class="hero-head"><h1>Three Worlds. Infinite Stories.</h1><p class="lede">Tri Agent Studio makes original animated short films: small mysteries, loud comedy and gentle adventures, each with its own channel.</p></div>
<div class="worlds">
{world("ort", "one-rule-town/", "One Rule Town", "Mysteries on a street where something is always slightly wrong.", "ort-house", "Milo, his dad and a corgi look up at a purple house at night with one lit window", True)}
{world("imt", "in-my-town/", "In My Town", "Small town. Total chaos. Comedy under a minute.", "imt-accuse", "Mayor Plop points an accusing finger while the town stands behind him", True)}
{world("fox", "foxys-forest/", "Foxy’s Forest", "A kind little fox, a glowing forest and big feelings.", "foxy-path", "Foxy the fox stands on a forest path among fireflies", True)}
</div>
</section>
<section class="sec split"><h2>Short films that finish their stories</h2><div><p class="lede">A short film still needs a problem, a turn and an ending. We build every one around an idea you can explain in a sentence, then spend our time on the faces, the timing and the last joke.</p><p class="dim">All characters, sets and stories are our own.</p><div class="row"><a class="btn quiet" href="{{r}}about/">How we work</a></div></div></section>
<section class="sec"><h2>Films to start with</h2><div class="films">{film("dog")}{film("hide")}{film("cake")}</div></section>
<section class="sec split" id="app"><h2>The Tri Agent Studio app</h2><div><p class="lede">Tri Agent Studio is also the name of the desktop app we built to publish these films. It uploads a finished film to one of our own three YouTube channels, sets its title, description, thumbnail, audience label and publication time, and checks that YouTube saved them correctly.</p><p class="dim">The app asks for Google permission to do exactly that on the studio’s own channels. It is not offered to the public and collects nothing about viewers.</p><div class="row"><a class="btn quiet" href="{{r}}privacy/">Privacy policy</a><a class="btn quiet" href="{{r}}terms/">Terms of service</a></div></div></section>
''')

page("one-rule-town/", "One Rule Town: animated mysteries | Tri Agent Studio", "One Rule Town is an animated mystery channel about Milo, a corgi named Biscuit and a town with very odd rules.", f'''
<section class="world-head"><div><h1>One Rule Town</h1><p class="lede">It looks like an ordinary street. Then the dog walks up to a house nobody has seen before, and he turns out to have his own door.</p><div class="row"><a class="btn" href="{CH["ort"]}">Open the channel</a></div></div>
<div class="pic">{pic("ort-house", "Milo, his dad and a corgi look up at a purple house at night with one lit window", "(max-width: 44rem) 92vw, 34rem", "", True)}</div></section>
<section class="sec split"><h2>Every rule has a reason. You find it last.</h2><div><p class="lede">Each film opens on something that cannot be right and spends the next half minute explaining it. The clue is usually on screen from the start.</p><p class="dim">The stories are strange, never cruel. The answer tends to be kinder than the fear.</p></div></section>
<section class="sec"><h2>Start here</h2><div class="films">{film("dog")}</div></section>
<section class="sec"><h2>Who lives here</h2><dl class="cast"><div><dt>Milo</dt><dd>Tells the story. Notices the one thing that does not fit.</dd></div><div><dt>Biscuit</dt><dd>His corgi. Knows more than he lets on.</dd></div><div><dt>Dad</dt><dd>Comes along, slightly behind, slightly worried.</dd></div></dl></section>
<section class="sec split"><h2>The early rules</h2><div><p class="dim">The channel began with short tales about a town that allows only so many of everything. They are still up.</p><div class="row"><a class="btn quiet" href="{yt("Nshl_Y2iJq0")}">Four Steps After Bedtime</a><a class="btn quiet" href="{yt("SyTtQp_VmZg")}">One Snack After Dark</a><a class="btn quiet" href="{yt("8GdMI-GXaX0")}">Two Questions a Day</a></div></div></section>
''', "ort")

page("in-my-town/", "In My Town: animated comedy | Tri Agent Studio", "In My Town is an animated comedy channel: a tiny blocky town, six neighbours and far too much chaos.", f'''
<section class="world-head"><div><h1>In My Town</h1><p class="lede">Bix has a bad idea. Dot saw it coming. Chonk is being a tree. Welcome to a very small town with far too much going on.</p><div class="row"><a class="btn" href="{CH["imt"]}">Open the channel</a></div></div>
<div class="pic">{pic("imt-tree", "Chonk stands behind a thin tree trunk with his arms out like branches", "(max-width: 44rem) 92vw, 34rem", "", True)}</div></section>
<section class="sec split"><h2>One joke, told properly</h2><div><p class="lede">Every film takes a single silly problem and lets it get worse. The comedy is in the faces and the falls, so it works with the sound off too.</p></div></section>
<section class="sec"><h2>Two to begin with</h2><div class="films">{film("hide")}{film("cake")}</div></section>
<section class="sec"><h2>Meet the neighbours</h2><dl class="cast"><div><dt>Dot</dt><dd>The only sensible person in town. It is exhausting.</dd></div><div><dt>Bix</dt><dd>All confidence, no plan.</dd></div><div><dt>Chonk</dt><dd>Big, gentle and committed to the bit.</dd></div><div><dt>Fizz</dt><dd>It’s not cake. Stop asking.</dd></div><div><dt>Lil Pebble</dt><dd>Smallest in town. Usually right.</dd></div><div><dt>Mayor Plop</dt><dd>In charge, in theory.</dd></div></dl></section>
''', "imt")

page("foxys-forest/", "Foxy’s Forest: gentle animated adventures | Tri Agent Studio", "Foxy’s Forest is a warm animated channel for young children about a kind little fox and the friends he meets.", f'''
<section class="world-head"><div><h1>Foxy’s Forest</h1><p class="lede">Little adventures. Big hearts. Foxy wanders a forest full of fireflies, finds someone who needs a friend, and stays until things feel better.</p><div class="row"><a class="btn" href="{CH["fox"]}">Open the channel</a></div></div>
<div class="pic">{pic("foxy-portrait", "Foxy the fox tilts his head and smiles", "(max-width: 44rem) 92vw, 34rem", "", True)}</div></section>
<section class="wide">{pic("foxy-wide", "Foxy on a forest path with pink mushrooms, tall pines and fireflies", "92vw", "reveal")}</section>
<section class="sec split"><h2>Stories at a small person’s pace</h2><div><p class="lede">Foxy listens, waits and tries again. Nothing jumps out and nobody is laughed at. There is a feeling in the middle of every story, and room to notice it.</p><p class="dim">The channel is new and the first films are on their way.</p></div></section>
<section class="sec split"><h2>For grown-ups</h2><div><p>This website has no adverts, no sign-up, no comments and no tracking, on this page or any other. The button above leaves our site and opens YouTube, where YouTube’s own rules and settings apply. Please choose what your child watches there.</p><div class="row"><a class="btn quiet" href="{{r}}privacy/">Read the privacy policy</a></div></div></section>
''', "fox")

page("about/", "About | Tri Agent Studio", "What Tri Agent Studio makes, how the films are produced and what we will not do.", '''
<div class="doc"><h1>About the studio</h1><p class="lede">Tri Agent Studio is a small independent animation studio. We make original short films and publish them on three YouTube channels.</p>
<h2>What we are trying to do</h2><p>Make animated films people finish, remember and send to someone else. We would rather redo a film than release one that almost works.</p>
<h2>Three channels, three tones</h2><p><a href="{r}one-rule-town/">One Rule Town</a> tells small mysteries. <a href="{r}in-my-town/">In My Town</a> is physical comedy. <a href="{r}foxys-forest/">Foxy’s Forest</a> is for young children. They share a studio, not a formula.</p>
<h2>How a film is made</h2><p>We write the story, create the voices, stage and animate the scenes in 3D with Blender, then light, mix and edit them on our own computer. Finished films are checked frame by frame, and the ones that fail go back.</p><p>AI tools help us with writing, code, animation and checking. The character voices are synthetic. They are not copies of any real person’s voice.</p>
<h2>What we hold ourselves to</h2><ul><li>Our own characters, sets and stories.</li><li>Titles that promise only what the film shows.</li><li>Honest labels for films made for children.</li><li>No bought views, subscribers or comments.</li></ul></div>
''')

mail = f'<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>' if EMAIL else ""
ISS = f"{REPO}/issues"
page("contact/", "Contact | Tri Agent Studio", "How to reach Tri Agent Studio about a film, a rights concern or a privacy request.", f'''
<div class="doc"><h1>Contact</h1><p class="lede">Questions about a film, a rights concern or a privacy request: here is where to send it.</p>
<h2>Write to the studio</h2>{mail}<p>Open a message on <a href="{ISS}">the website’s public message board on GitHub</a>. It needs a free GitHub account, and anyone can read it, so please leave out personal details.</p>
<h2>Report a rights problem</h2><p>If you think something of ours uses your work, name, voice or likeness, <a href="{{r}}terms/#rights">here is what to send us</a>.</p>
<h2>Talk about a film</h2><p>Leave a comment under the film on <a href="{CH["ort"]}">One Rule Town</a> or <a href="{CH["imt"]}">In My Town</a>.</p>
<h2>No form, on purpose</h2><p>We do not ask for your name, address or email on this site, so there is nothing here to fill in.</p></div>
''')

G = "https://developers.google.com/terms/api-services-user-data-policy"
page("privacy/", "Privacy policy | Tri Agent Studio", "What this website and the studio’s YouTube publishing tool access, store and share.", f'''
<div class="doc"><h1>Privacy policy</h1><p class="lede">This page covers two things: this website, and the <strong>Tri Agent Studio app</strong>, the private tool the studio uses to publish to its own YouTube channels.</p><p class="dim">Last updated {UPDATED}</p>
<h2>This website</h2><p>The site has no accounts, forms, cookies, analytics, adverts or embedded players. It does not store anything on your device beyond your browser’s normal cache.</p><p>It is hosted on GitHub Pages. GitHub records visitors’ IP addresses for security, as described in the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a>. We do not receive those records. Links to YouTube and GitHub open their sites, where their own policies apply.</p>
<h2>The Tri Agent Studio app</h2><p>The app is a desktop program that uploads and schedules the studio’s own films. On Google’s sign-in screen it appears as <strong>Tri Agent Studio</strong>. It is not offered to the public, and visitors to this website cannot sign in to it. It uses <strong>YouTube API Services</strong>.</p>
<h2>What the app accesses, and why</h2><p>When a studio channel is connected, Google asks its owner to allow these three things:</p><dl class="cast"><div><dt>View the YouTube account</dt><dd>Confirm that the right channel is connected, and read back the status, settings and public statistics of the studio’s own videos.</dd></div><div><dt>Upload videos</dt><dd>Send finished films and their titles, descriptions and thumbnails to the studio’s own channels.</dd></div><div><dt>Manage the YouTube account</dt><dd>Set publication times, visibility, thumbnails and the made-for-kids label on those films.</dd></div></dl><p>The app reads the connected channel’s name and identifier, the studio’s own videos, their settings and processing status, and their public counts of views, likes and comments. It does not read Gmail, contacts, Drive or any other Google service. It works only with channels run by the studio and does not collect information about viewers.</p>
<h2>Where it is kept</h2><ul><li>The long-lived sign-in key is stored in Windows Credential Manager on the studio’s computer. The app refuses to store it as plain text.</li><li>Short-lived access keys stay in memory while the app runs.</li><li>Upload records, video identifiers and channel statistics are saved in files on the studio’s computer.</li></ul>
<h2>How long it is kept</h2><p>The sign-in key is kept until it is revoked, expires or is deleted. Upload records and statistics are kept while the studio needs them to run the channels. There is no fixed automatic deletion date for them today.</p>
<h2>Who sees it</h2><p>Films and their details go to YouTube, because that is what publishing is. The studio also works with AI assistants from Anthropic and OpenAI, and video details and channel statistics may be shown to them while planning and checking work. Sign-in keys are not given to them. We do not sell this data or use it for advertising.</p>
<h2>Google’s rules</h2><p>The app’s use and transfer of information received from Google APIs will adhere to the <a href="{G}">Google API Services User Data Policy</a>, including its Limited Use requirements. YouTube’s own handling of data is described in the <a href="http://www.google.com/policies/privacy">Google Privacy Policy</a>, and use of YouTube is subject to the <a href="https://www.youtube.com/t/terms">YouTube Terms of Service</a>.</p>
<h2>Removing access and data</h2><p>The owner of a connected channel can remove the app’s access at any time from <a href="https://security.google.com/settings/security/permissions">Google’s security settings</a>. The app also has its own command that revokes the key with Google and deletes the local copy. To ask for stored channel data to be deleted, use the <a href="{{r}}contact/">contact page</a>.</p>
<h2>Children</h2><p>Foxy’s Forest is made for young children. This website does not ask anyone, of any age, for personal information. What YouTube collects when a film is watched there is covered by Google’s policy.</p>
<h2>Changes and questions</h2><p>If the site or the app starts doing something different, this page will change first and the date above will be updated. Questions go through the <a href="{{r}}contact/">contact page</a>.</p></div>
''')

page("terms/", "Terms of service | Tri Agent Studio", "The terms for using this website and the studio’s YouTube publishing tool.", f'''
<div class="doc"><h1>Terms of service</h1><p class="lede">These are the terms for using this website and, for the studio itself, its YouTube publishing tool.</p><p class="dim">Last updated {UPDATED}</p>
<h2>Using this website</h2><p>You are welcome to read it, link to it and share it. Please do not try to break it, or use it to mislead anyone about who made our films.</p>
<h2>Copyright</h2><p>© 2026 Tri Agent Studio. All rights reserved. The films, characters, pictures, text, logo and design on this site are the work of Tri Agent Studio, except for third-party material, which belongs to its owners. We make some of this work with the help of AI tools, and we claim the rights the law gives us in it.</p><p>You may link to the site, share our YouTube links, and quote or use the work where the law allows it without permission. For anything else, including re-uploading a film, selling or adapting the work, or making products from it, get our written permission first.</p><p>The Archivo typeface belongs to its authors and is used under the SIL Open Font License.</p>
<h2>Other people’s names and marks</h2><p>Tri Agent Studio is independent. YouTube and Google are trademarks of Google LLC, and GitHub is a trademark of GitHub, Inc. We name them only to say where our films and this site are hosted. No company named here sponsors, endorses or is a partner of the studio.</p><p>The characters and events in our films are fictional. Any resemblance to real people or events is unintended.</p>
<h2 id="rights">Report a rights problem</h2><p>We take other people’s rights seriously. If you believe something on this site or in one of our films uses your work, name, voice or likeness without permission, tell us through the <a href="{{r}}contact/">contact page</a>. Please include:</p><ul><li>the page or film, with its link, and the moment in the film if there is one;</li><li>what is yours, and where the original can be seen;</li><li>whether you own it or act for the owner.</li></ul><p>We will look into it, and correct or remove what should not be there. The contact page is public, so leave out private details. For a film on YouTube you can also use <a href="https://support.google.com/youtube/answer/2807622">YouTube’s own copyright process</a>.</p>
<h2>YouTube</h2><p>Our films are shown on YouTube, and the Tri Agent Studio app uses YouTube API Services. By watching there or using the app you agree to the <a href="https://www.youtube.com/t/terms">YouTube Terms of Service</a>.</p>
<h2>The Tri Agent Studio app</h2><p>The Tri Agent Studio app, shown on Google’s sign-in screen as Tri Agent Studio, is for the studio’s own channels only. It is not a public service, and no one else is invited to connect an account to it. The <a href="{{r}}privacy/">privacy policy</a> explains what it accesses.</p>
<h2>Links to other sites</h2><p>We link to YouTube, Google and GitHub. We do not control them, and their terms apply once you are there.</p>
<h2>No guarantees</h2><p>The site is free and offered as it is, for information and entertainment. We try to keep it correct and online but cannot promise that it always will be.</p><p>As far as the law allows, the studio is not responsible for loss caused by using this site, by it being unavailable, or by other sites we link to. Nothing in these terms removes rights or responsibilities that the law does not let us remove, including your rights as a consumer.</p>
<h2>Changes and contact</h2><p>We may update these terms and will change the date above when we do. Questions go through the <a href="{{r}}contact/">contact page</a>.</p></div>
''')

page("404", "Page not found | Tri Agent Studio", "This page does not exist.", '''
<div class="doc"><h1>Nobody lives at this address</h1><p class="lede">The page has moved or never existed.</p><div class="row"><a class="btn" href="{r}">Back to the studio</a></div></div>
''', index=False)

pages = ["", *(p for p, _ in NAV), "privacy/", "terms/"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE}{p}</loc></url>\n" for p in pages) + "</urlset>\n", encoding="utf-8", newline="\n")
(OUT / ".nojekyll").write_text(""); (OUT / "assets/icon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path fill="#0b0d10" d="M0 0h32v32H0z"/><path fill="#e0b35c" d="M5 9h6v18H5z"/><path fill="#ff8a2b" d="M13 5h6v22h-6z"/><path fill="#ffd966" d="M21 9h6v18h-6z"/></svg>\n', newline="\n")
print(len(pages) + 1, "pages")
