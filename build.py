"""python3 build.py: writes the pages. Plain HTML, no cookies, no scripts, nothing loaded from elsewhere."""
from html import escape
import sys
from pathlib import Path

MAIL = "ameed.say3h@gmail.com"
DAY = "28 December 2026"
NEWER = {("snipfold", "privacy"): "31 December 2026", ("snipfold", "terms"): "31 December 2026", ("kamifold", "privacy"): "29 December 2026", ("driftpiece", "privacy"): "29 December 2026", ("embroidery", "privacy"): "31 December 2026", ("embroidery", "terms"): "1 January 2027"}  # pages that changed after that day
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
CANCEL = "https://support.apple.com/118428"
REFUND = "https://reportaproblem.apple.com"

APPS = {
    "kamifold": {
        "name": "Kamifold",
        "line": "Origami, one calm step at a time.",
        "colours": ("#1f6b57", "#0f3d32", "#fbf7ee"),
        "about": [
            "Kamifold shows how to fold about a thousand origami models. You see the paper before and after each step, "
            "and between them the paper folds itself in 3D.",
            "All lessons and every model of difficulty 1 are free, without a limit. So are the first 8 models of the path from sailboat to crane.",
        ],
        "privacy": [
            ("In short", [
                "Nothing is sent unless you say yes. There is no account, no advertising, no tracking across other apps and no "
                "use of the camera."]),
            ("If you say yes to sharing how you use the app", [
                "The app then tells us how it is used: which screens and buttons are used, from which groups models are "
                "opened, how difficult they are and how far people get, which lessons and which models of the path from "
                "sailboat to crane are folded, whether a step is folded with the finger or watched, roughly how many folds "
                "a free sheet has, what is done with models of your own but never their names, whether a model came to lie "
                "on your table, whether there is a subscription and whether buying worked, and whether something could not "
                "be saved or loaded. With it go the time, the version and the language of the app, and whether it runs on "
                "a phone or a tablet.",
                "A random number tells us that two of these notes come from the same device. It is made when you say yes, "
                "and it says nothing about who you are.",
                "We never send your name, your mail address, your location or anything you type.",
                "The notes go to Mixpanel, a service that counts them for us and keeps them in the European Union. We ask "
                "it not to work out where you are. We use the notes only to make the app better.",
                "You can change your answer in the settings at any time. If you switch it off, the app deletes the random "
                "number and every note that still waits. Mixpanel deletes every note by itself, two years after "
                "its day. They hold nothing that says who you are, so we cannot find the notes of one person "
                "afterwards. Mixpanel may use them only for us and has to protect them as we do.",
                "If you are under 16, ask a parent before you say yes."]),
            ("What stays on your device", [
                "Kept on your device only: the step where you stopped, the models you finished, your favourites, whether "
                "music and sounds are on, and whether the app has asked you for a rating or about sharing before."]),
            ("Payments", ["Apple handles all payments. We do not see your name, your address or your payment details."]),
            ("If you write to us", [
                "We then have your mail address and what you wrote. We use it only to answer you, and delete it when you ask."]),
        ],
        "terms": [
            ("What is free", ["All lessons and every model of difficulty 1 are free, without a limit. So are the first 8 models of the path from sailboat to crane."]),
            ("The subscription", [
                "All other models need the subscription, for a month or for a year. The app shows the "
                "price in your currency before you buy.",
                "Apple takes the payment from your Apple account. The subscription renews automatically until you cancel "
                "it in the settings of your Apple account, at least 24 hours before the period ends.",
                f"Apple decides about refunds: <a href='{REFUND}'>reportaproblem.apple.com</a>."]),
        ],
        "support": [
            ("How do I cancel the subscription?", [
                f"In the settings of your Apple account, under Subscriptions. <a href='{CANCEL}'>Apple explains it here</a>."]),
            ("I paid, but the models are locked", [
                "Open the settings of Kamifold and tap Restore. Use the Apple account with which you paid."]),
            ("My paper looks different", ["Tap the question mark on the step. It shows common mistakes and how to undo them."]),
            ("How do I switch off music and sounds?", ["In the settings of Kamifold. There is a switch for each."]),
        ],
    },
    "driftpiece": {
        "name": "Driftpiece",
        "line": "A jigsaw of living landscapes.",
        "colours": ("#24506b", "#12293b", "#f6f4ee"),
        "about": [
            "Put a landscape together piece by piece. When the last piece is in its place, the scene comes to life.",
            "The section First Light is free. Each other section is bought once and stays yours, or all of them together.",
        ],
        "privacy": [
            ("In short", [
                "There is no account, no advertising and no tracking across apps. Unless you say yes to our question, Driftpiece tells us nothing at all."]),
            ("If you say yes to sharing how you use the app", [
                "After your first finished puzzle the app asks once whether it may tell us how it is used. A yes helps us make it better. A no, or closing the question, changes nothing.",
                "After a yes we learn which screens and buttons are used, in which section and size a puzzle is played and how far somebody gets, whether buying or fetching a section worked, whether something could not be saved or loaded and how smoothly the pieces move. With it come the version of the app, its language and whether the device is an iPhone or an iPad.",
                "It never contains your name, your pictures, the name of a scene, where you are, or anything about your payment.",
                "These notes go to Mixpanel, a service that counts them for us and keeps them in the European Union. They carry a random number that exists only on your device and says nothing about who you are. Every note is deleted two years after its day at the latest.",
                "You can change your answer at any time in the settings of Driftpiece. Switching it off deletes the random number and everything that waits to be sent. After that nobody can tell which older notes came from your device, so we cannot find and delete them one by one either.",
                "If you are under 16, please ask a parent before you say yes."]),
            ("What stays on your device", [
                "Your progress, your gallery and the making of each scene stay on your device and in its normal backup.",
                "A picture is added to Photos only when you choose that while sharing. Driftpiece cannot see your other photos.",
                "A picture that you share goes only where you send it."]),
            ("Sections", ["The pictures, films and music of a section come from Apple when you need them. Driftpiece does not learn who fetches them."]),
            ("Payments", ["Apple handles the purchase. Driftpiece does not see your payment details."]),
            ("If you write to us", [
                "We then have your mail address and what you wrote. We use it only to answer you, and delete it when you ask."]),
        ],
        "terms": [
            ("What you can buy", [
                "The section First Light is free. You can buy each other section by itself, or all sections at once, with "
                "every one that comes later. You pay once, and it stays yours for good. It is no subscription. The app shows the price in your currency before you buy.",
                f"Apple handles payment and refunds: <a href='{REFUND}'>reportaproblem.apple.com</a>."]),
            ("The scenes", [
                "They are drawn by mathematical formulas, written for this app with the help of an AI. You may use a "
                "picture that you share or save in any private way."]),
        ],
        "support": [
            ("I bought a section, but it is locked", [
                "Tap Restore purchases, on the page of a section or in the settings. Use the Apple account with which you paid."]),
            ("Can I get my money back?", [f"Apple decides about refunds: <a href='{REFUND}'>reportaproblem.apple.com</a>."]),
            ("What happens when I say yes to sharing how I use the app?", ["We learn which screens and buttons are used and how far a puzzle gets, never who you are. The <a href='privacy.html'>privacy policy</a> says it in full, and the switch is in the settings."]),
            ("A section could not be fetched", ["Check the network and the free room on your device, then tap Try again. What you bought stays yours."]),
            ("Where are my pictures after I changed my device?", ["Your gallery is part of the normal backup of your device. What you bought comes back with Restore purchases."]),
            ("Can I make room on my device?", ["Yes. In the settings, under Fetched sections, you can remove a section. Your finished scenes stay, and it is fetched again when you open it."]),
            ("How do I switch off the music?", ["Tap the note on the main screen. The sounds of nature have a switch of their own there."]),
            ("Do I need a network?", ["To buy, to restore, and once for each section when it is fetched. Everything else works without one."]),
        ],
    },
    "embroidery": {
        "name": "Embroidery",
        "line": "See a picture. Sew it yourself.",
        "colours": ("#2b52be", "#182550", "#ffffff"),
        "about": [
            "You see a picture made of coloured squares, and beside it lies empty cloth in a wooden hoop. Choose a thread, pull your finger across the cloth, and the picture appears in cross stitch.",
            "There are 1,000 levels and five ways to play. The first 100 levels are free. The others come in packs of 100, or all at once together with pictures from as many photos of your own as you like.",
        ],
        "privacy": [
            ("In short", ["There is no account, no advertising and no tracking across apps. Unless you say yes to our question, Embroidery tells us nothing at all."]),
            ("If you say yes to sharing how you use the app", [
                "After a few finished levels the app asks once whether it may tell us how it is used. A yes helps us make it better. A no, or closing the question, changes nothing.",
                "After a yes we learn which screens and buttons are used, which kinds of levels are played, how far somebody gets and roughly how long it takes, which cloth, wood or music is changed, and whether buying worked. With it come the version of the app, its language and whether the device is an iPhone or an iPad.",
                "It never contains your name, your photos, the names of your pictures, where you are, or anything about your payment.",
                "These notes go to Mixpanel, a service that counts them for us and keeps them in the European Union. They carry a random number that exists only on your device and says nothing about who you are. Every note is deleted two years after its day at the latest.",
                "You can change your answer at any time in the settings of Embroidery. Switching it off deletes the random number and everything that waits to be sent. After that nobody can tell which older notes came from your device, so we cannot find and delete them one by one either.",
                "If you are under 16, please ask a parent before you say yes."]),
            ("What stays on your device", [
                "Your stitches, your stars, your settings and the pictures from your photos stay on your device and in its normal backup. If you delete the app, they are deleted too.",
                "The app sees only the photos that you choose yourself. A chosen photo becomes a picture on your device, and is never sent anywhere.",
                "A picture that you share goes only where you send it. It is added to Photos only when you choose that while sharing."]),
            ("Payments", ["Apple handles the purchase. We see neither your name nor how you pay."]),
            ("If you write to us", ["We then have your mail address and what you wrote. We use it only to answer you, and delete it when you ask."]),
        ],
        "terms": [
            ("What is free", ["The first 100 levels are free, with every feature, and so is one picture from a photo of your own."]),
            ("What you can buy", [
                "Levels 101 to 1,000 come in nine packs of 100, and you can buy each pack by itself. Or you buy all levels at once, and with them pictures from as many of your photos as you like. You pay once, and it stays yours for good. It is no subscription. The app shows the price in your currency before you buy.",
                f"Apple handles payment and refunds: <a href='{REFUND}'>reportaproblem.apple.com</a>."]),
            ("Your pictures and ours", [
                "Your own pictures belong to you. Please use only photos that you are allowed to use.",
                "The pictures of the levels were designed for this app with the help of an AI. You may use a picture of your finished hoop in any way you like."]),
        ],
        "support": [
            ("Where can I sew?", ["On the cloth inside the red stitched hem. A touch on the felt around it lights the hem up."]),
            ("A stitch is wrong. How do I change it?", [
                "Take the right thread and tap the stitch, or begin a drag on it, and it is sewn over. With the scissors you take stitches out. Undo takes back the last move."]),
            ("I do not know how to go on", [
                "Tap Hint. It says what is different and where, as often as you like, and costs nothing. In a secret picture it tells you which row or column to look at next. In each pack three levels are always open, so you can also try another one."]),
            ("My picture looks right, but I miss a star", [
                "One star needs 75 %, two need 90 %, three need 98 %. Tap Improve it, and the app shows each difference."]),
            ("I paid, but a pack or a second photo is still locked", ["Open the settings and tap Restore purchase. Use the Apple account with which you paid."]),
            ("Can I get my money back?", [f"Apple decides about refunds: <a href='{REFUND}'>reportaproblem.apple.com</a>."]),
            ("How do I switch off the music, or make it quieter?", ["In the settings, under Sound and touch. There you can also choose another piece."]),
            ("What happens when I say yes to sharing how I use the app?", ["We learn which screens and buttons are used and how far a level gets, never who you are. The <a href='privacy.html'>privacy policy</a> says it in full, and the switch is in the settings."]),
            ("Do I need a network?", ["Only to buy and to restore. Everything else works without one. If you share how the app is used, those notes are sent when there is one."]),
        ],
    },
    "snipfold": {
        "name": "Snipfold",
        "line": "Cut the folded paper, and see what opens.",
        "colours": ("#2f7d59", "#17402f", "#fbf4e6"),
        "about": [
            "You see a piece cut from paper. A sheet folds itself. Cut as you like, open it, and see how alike both are.",
            "There are 500 puzzles in ten collections. First Cuts, with 50 puzzles, is free. Each other collection is bought once and stays yours.",
        ],
        "privacy": [
            ("In short", [
                "There is no account, no advertising and no tracking across apps. Unless you say yes to our question, Snipfold tells us nothing at all."]),
            ("If you say yes to sharing how you use the app", [
                "After your first solved puzzle the app asks once whether it may tell us how it is used. A yes helps us make it better. A no changes nothing.",
                "After a yes we learn which puzzles are begun, solved, repaired or left and with how many stars, when a hint is taken or a step is taken back, which collections are looked at or bought, when a piece is shared or cut again, and which switches are changed. With it come the version of the app, its language and whether the device is an iPhone or an iPad.",
                "It never contains your name, where you are, what you drew, a picture, which aids you use, or anything about your payment.",
                "These notes go to Mixpanel, a service that counts them for us and keeps them in the European Union. They carry a random number that exists only on your device and says nothing about who you are. Every note is deleted two years after its day at the latest.",
                "You can change your answer at any time in the settings of the app. Switching it off deletes the random number and everything that waits to be sent. After that nobody can tell which older notes came from your device, so we cannot find and delete them one by one either.",
                "If you are under 16, please ask a parent before you say yes."]),
            ("What stays on your device", [
                "Your solved pieces, the sheets that wait and your settings stay on your device and in its normal backup.",
                "A picture that you share goes only where you send it. If you tap Save Image, your device asks you once whether the app may add pictures to your photos. The app never sees the photos that are there."]),
            ("Payments", ["Apple handles the purchase. The app does not see your payment details."]),
            ("If you write to us", [
                "We then have your mail address and what you wrote. We use it only to answer you, and delete it when you ask."]),
        ],
        "terms": [
            ("What you can buy", [
                "The collection First Cuts is free, with all its puzzles, all tools and all hints. You can buy each other collection by itself. "
                "You pay once, and it stays yours for good. It is no subscription. The app shows the price in your currency before you buy.",
                f"Apple handles payment and refunds: <a href='{REFUND}'>reportaproblem.apple.com</a>."]),
            ("The puzzles", [
                "They were designed for this app with the help of an AI. You may use a picture of your piece in any way you like."]),
        ],
        "support": [
            ("My piece looks right, but it does not pass", [
                "The dark shape shows the wanted piece over yours. Tap Repair it: your sheet comes back with all cuts, and you can take back only the last one. Where the piece lies, how it is turned and how large it is does not matter, but its form and its holes do."]),
            ("I do not know how to go on", ["Tap Hint. It shows the next cut in red, as often as you like, and costs nothing. Three puzzles always lie open, so you can also try another one."]),
            ("I bought a collection, but it is locked", ["Open the settings and tap Restore purchases. Use the Apple account with which you paid."]),
            ("Can I get my money back?", [f"Apple decides about refunds: <a href='{REFUND}'>reportaproblem.apple.com</a>."]),
            ("How do I switch off sounds and vibration?", ["In the settings. There is a switch for each."]),
            ("Do I need a network?", ["Only to buy and to restore. Everything else works without one."]),
            ("Can one play with VoiceOver?", ["Yes. Activate one point of the paper and then another, and a straight cut goes between them. A hint can be carried out with an action of the paper."]),
        ],
    },
}
LICENCE = ("Everything else", [f"For everything not written here, <a href='{EULA}'>Apple's standard licence</a> applies."])
CHANGES = ("Changes", ["If this text changes, the new version stands here with its date."])
TITLES = {"privacy": "Privacy policy", "terms": "Terms of use", "support": "Support"}

STYLE = """
*{box-sizing:border-box}body{margin:0;font:18px/1.6 ui-rounded,-apple-system,system-ui,sans-serif;color:#1b2623;background:var(--b)}
header{background:linear-gradient(160deg,var(--a),var(--b));color:var(--p);padding:44px 20px 88px;text-align:center}
header img{width:104px;height:104px;border-radius:24px;box-shadow:0 10px 26px #0006}
h1{font-size:clamp(30px,7vw,46px);line-height:1.15;margin:18px 0 4px}header p{margin:0;opacity:.9}
main{max-width:720px;margin:-52px auto 0;padding:0 16px 24px}
section{background:var(--p);padding:30px clamp(20px,5vw,40px) 34px;box-shadow:0 14px 34px #0005;border-radius:4px}
h2{font-size:21px;margin:28px 0 6px}h2:first-child{margin-top:0}p{margin:0 0 12px}a{color:var(--a);font-weight:600}
nav{display:flex;gap:6px 22px;flex-wrap:wrap;justify-content:center;padding:14px 16px 44px}nav a,footer a{color:var(--p)}
nav a{padding:8px 2px}.day{opacity:.7;font-size:15px}
"""


def page(app: dict, title: str, body: str, up: str = "") -> str:
    a, b, p = app["colours"]
    links = "".join(f"<a href='{n}.html'>{t}</a>" for n, t in TITLES.items())
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(app['line'])}"><link rel="icon" href="icon.png">
<style>:root{{--a:{a};--b:{b};--p:{p}}}{STYLE}</style></head><body>
<header><a href="index.html"><img src="icon.png" alt="{app['name']}"></a><h1>{escape(up or app['name'])}</h1><p>{escape(app['name'] if up else app['line'])}</p></header>
<main><section>{body}</section></main><nav><a href="index.html">{app['name']}</a>{links}</nav></body></html>
"""


def parts(some: list) -> str:
    return "".join(f"<h2>{h}</h2>" + "".join(f"<p>{t}</p>" for t in texts) for h, texts in some)


here = Path(__file__).parent
# `python3 build.py embroidery` writes that app and the first page only. Kamifold's privacy.html online is changed by hand for its
# version 1.0, and the text above is not: write kamifold only when both say the same.
for folder, app in APPS.items():
    if sys.argv[1:] and folder not in sys.argv[1:]:
        continue
    to = here / folder
    (to / "index.html").write_text(page(app, app["name"], "".join(f"<p>{t}</p>" for t in app["about"])))
    ask = ("Questions?", [f"Write to <a href='mailto:{MAIL}'>{MAIL}</a>."])
    for name, title in TITLES.items():
        some = app[name] + ([LICENCE] if name == "terms" else []) + ([CHANGES] if name != "support" else []) + [ask]
        day = "" if name == "support" else f"<p class='day'>Of {NEWER.get((folder, name), DAY)}</p>"
        (to / f"{name}.html").write_text(page(app, f"{title} – {app['name']}", parts(some) + day, title))
NAMES = ", ".join(a["name"] for a in APPS.values())
first = {"name": "Apps", "line": NAMES, "colours": ("#3b4a46", "#1c2623", "#fbf7ee")}
cards = "".join(
    f"<h2><a href='{f}/index.html'>{a['name']}</a></h2><p>{a['line']}</p>" for f, a in APPS.items())
html = page(first, "Quiet apps", cards)
html = html[: html.index("<header>")] + f"<header><h1>Quiet apps</h1><p>{NAMES}</p></header>" + html[html.index("<main>") : html.index("<nav>")] + "</body></html>\n"
(here / "index.html").write_text(html.replace('<link rel="icon" href="icon.png">', '<link rel="icon" href="kamifold/icon.png">'))
