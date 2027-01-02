#!/usr/bin/env python3
"""Builds the guide pages in docs/ from the bodies below. Run after any edit and commit docs/. Fails on any dash.

The look is the Zanoshky Standard, the same as the Fileglow guide: docs/tokens.css is a copy of the house
tokens (never edit it here), docs/style.css the guide's own parts. Both are inlined into every page so no
stylesheet holds up the first paint. Every label in these pages is the app's own word, taken from its code."""
import re
from pathlib import Path

D = Path(__file__).parent / "docs"
REPO = "https://github.com/Zanoshky/steward-app"
PLAY = "https://play.google.com/store/apps/details?id=com.zanoshky.steward"
SITE = "https://zanoshky.github.io/steward-app/"
HOME_TITLE = "Steward: live flight tracker for Android"
MAIL = "support@zanoski.com"
SUBS = "https://play.google.com/store/account/subscriptions"
NAV = [("index.html", "Home"), ("guide.html", "Guide"), ("cookbook.html", "Cookbook"), ("runbook.html", "Runbook"), ("faq.html", "Questions"), ("report.html", "Report a bug")]

CSS = "\n".join((D / f).read_text() for f in ("tokens.css", "style.css"))
CSS = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
CSS = re.sub(r"\s*\n\s*", "\n", CSS).strip()


PAGES = []


def page(name, title, desc, body):
    for bad in ("\u2014", "\u2013", " - "):
        if bad in body or bad in desc:
            raise SystemExit(f"{name}: dash {bad!r} in copy")
    url = SITE if name == "index.html" else SITE + name
    PAGES.append(url)
    full_title = HOME_TITLE if name == "index.html" else f"{title} · Steward user guide"
    ld = ""
    if name == "index.html":
        ld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"SoftwareApplication",'
              '"name":"Steward: Live Flight Tracker","operatingSystem":"Android 10 or later","applicationCategory":"TravelApplication",'
              f'"description":"{desc}","url":"{PLAY}",'
              '"offers":{"@type":"Offer","price":"0","priceCurrency":"EUR","description":"Free to install. Steward needs a monthly or yearly plan or a flight pack, bought in the app."},'
              '"publisher":{"@type":"Person","name":"Marko Zanoški","url":"https://zanoski.com"}}</script>\n')
    nav = "".join(f'<a class="hide-s" href="{h}"{" aria-current=\"page\"" if h == name else ""}>{t}</a>' for h, t in NAV)
    foot = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == name else ""}>{t}</a>' for h, t in
                   [("index.html", "Home"), ("guide.html", "Guide"), ("faq.html", "Questions"), ("report.html", "Report a bug"),
                    ("privacy.html", "Privacy"), ("delete.html", "Delete data"), ("terms.html", "Terms")])
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#f6f7f9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
{ld}
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/jetbrains-mono-bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/inter-regular.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="img/icon.svg" alt="" width="34" height="34"><span>Steward</span></a>
    <nav aria-label="Guide pages">{nav}<a class="key" href="{PLAY}">Get the app</a></nav>
  </div>
</header>
<main id="main" class="page">
  <div class="wrap">
{body}
  </div>
</main>
<footer>
  <div class="wrap">
    <span>Steward by <a href="https://zanoski.com">Marko Zanoski</a></span>
    <nav aria-label="Footer">{foot}</nav>
    <p class="lic">Marko Zanoski shares the guide text and images under CC BY 4.0. The Steward app itself is proprietary.</p>
  </div>
</footer>
</body>
</html>
"""
    (D / name).write_text(html)
    print(name)


page("index.html", "Home", "Steward is an Android flight tracker. It keeps your gate and times live on the lock screen. Android 10 and up, plans from 4.99 a month.", f"""
    <p class="lbl">User guide</p>
    <h1>Steward</h1>
    <p><strong>Steward: Live Flight Tracker is an Android app for people who fly.</strong> It runs on Android 10 and up. It is free to install. You then pay for the flights you follow, with a monthly or yearly plan from 4.99 a month, or with a flight pack that you buy once. New subscribers get 3 days free from Google Play. It has no ads, no sign in and no tracking. <a href="{PLAY}">Get it on Google Play</a>.</p>
    <p class="lede">Your flight, live on the lock screen. Steward finds your trips and keeps the gate and the times on your lock screen. It tells you the moment something changes. Then you can stop checking the airline app.</p>
    <p>Steward is for flights only. It has no ads, no tracking and no sign in. You need a subscription or a flight pack to use it. Every plan starts with 3 days free from Google Play. The <a href="cookbook.html">cookbook</a> has short recipes. The <a href="runbook.html">runbook</a> has fixes.</p>
    <div class="keys">
      <a class="key filled" href="guide.html">Read the guide</a>
      <a class="key tonal" href="report.html">Report a bug or ask for a feature</a>
    </div>

    <div class="doc">
      <h2>What it does</h2>
      <dl class="rows plate">
        <div><dt>Live on the lock screen</dt><dd>From 2 hours before departure, one live update shows the gate, a countdown and one bar for the whole trip. On Android 16 and newer it shows in the status bar as a small chip.</dd></div>
        <div><dt>Alerts that matter</dt><dd>You get alerts for gate changes, delays, diversions, boarding, take off, landing, the arrival gate and the bag belt. If an airline cancels a flight, Steward shows the other nonstop flights on the route.</dd></div>
        <div><dt>No typing</dt><dd>Use the flight bookings in your calendar, a boarding pass PDF, a Wallet pass or a screenshot of the barcode. Steward adds every leg with its seat.</dd></div>
        <div><dt>Share your ETA</dt><dd>Send a live link to the person who picks you up. The link has a card of the route, the times and the status. The page follows the flight live in any browser. It gives the arrival in the time of the reader. It shows the flight only, never your seat or name. It ends a few hours after you land.</dd></div>
        <div><dt>Your plane</dt><dd>See how often your flight leaves and lands late. See a photo of the very plane with its age, seats and engines. See the plane before yours.</dd></div>
        <div><dt>Your pass stays yours</dt><dd>Steward seals boarding passes on the phone and keeps them out of screenshots. Over the lock screen, only the pass for the flight you are at the airport for shows.</dd></div>
      </dl>

      <h2>Plans</h2>
      <p>Every plan has every feature and covers every phone you have. Plans differ only in the number of flights you follow each month. Each plan is monthly or yearly. New subscribers get 3 days free from Google Play.</p>
      <dl class="rows plate">
        <div><dt>Steward</dt><dd>10 flights a month. 4.99 a month or 29.99 a year.</dd></div>
        <div><dt>Pro</dt><dd>30 flights a month. 9.99 a month or 59.99 a year.</dd></div>
        <div><dt>Unlimited</dt><dd>Unlimited flights. 19.99 a month or 99.99 a year.</dd></div>
      </dl>
      <p style="margin-top:12px">These are the listed prices in US dollars. Before you pay, Google Play shows your own price in your money, with tax.</p>
    </div>
""")

page("guide.html", "Guide", "How to use Steward: Flights, how to add a flight, the flight sheet, connections, Your plane, the live update, alerts, the boarding pass, Share ETA, Settings and the subscription.", f"""
    <div class="doc">
    <p class="lbl">Guide</p>
    <h1>How Steward works</h1>

    <h2>The first start</h2>
    <p>Steward runs on Android 10 or newer. It has no account and no sign in. A paid flight data service watches every trip you follow, live. Because of this, you need a subscription or a flight pack to use Steward. There is no free version and there are no ads. New subscribers get 3 days free through Google Play.</p>
    <p>Steward asks for notifications, so that alerts can reach you. It asks for other permissions only when you turn on the thing that needs them. It asks for the calendar for Read my calendar. It asks for a rough location for From where I am.</p>

    <h2>One screen</h2>
    <p>Steward is one screen. It shows your flights, with the next one on top. The plus adds a flight. The gear opens Settings.</p>

    <h2>Flights</h2>
    <p>Flights is the home screen. It shows your next flight on one view. The view has a slim card with the number, the route and the day (LH 400 | ZAG to LHR | Thu, Nov 19). It has one sentence about what happens next. It has the whole day on one timeline.</p>
    <p>Swipe the card to move between flights. Tap the slim card to open the flight sheet. The flight sheet has the photo of your plane, the seat, the aircraft and the distance. It has Share, Directions and Stop following.</p>
    <p>A flight that you just added opens here. It has no screen of its own. One hour after a flight lands, a flight with no next leg says Flight complete, with its air time and distance. The one button is Stop following.</p>
    <dl class="rows plate">
      <div><dt>Found in your calendar</dt><dd>If Read my calendar is on, the flights that Gmail put in your calendar wait here. Tap Add to add a flight. Tap Not mine to hide it.</dd></div>
      <div><dt>Travel day</dt><dd>On the day you fly, the next flight fills the top in big type. It shows the gate (or Gate soon), when the flight leaves and the time to go. It has Boarding pass and Share ETA buttons.</dd></div>
      <div><dt>Get gate and delay alerts</dt><dd>This card shows when notifications are off. Tap Turn on to fix it.</dd></div>
      <div><dt>Your trips are not watched</dt><dd>If you have no live subscription and no pack flights, your trips stay here to read. Tap See plans to start or restart a subscription, or buy a flight pack.</dd></div>
    </dl>

    <h2>Add a flight</h2>
    <p>Tap the add button. Type the flight number, for example OU 410. Pick the day from the chips above the box (Later picks any day). The times are local to the departure airport.</p>
    <dl class="rows plate">
      <div><dt>Find in my calendar</dt><dd>Steward reads your calendar on the phone. It lists the flights that Gmail put there.</dd></div>
      <div><dt>Share a booking</dt><dd>In Gmail or the airline app, tap Share and pick Steward. Steward finds the flight numbers and the date in the text. It looks them up. It keeps nothing else from the email.</dd></div>
      <div><dt>Read a boarding pass</dt><dd>Use a screenshot of the pass from your photos, or a PDF or Wallet pass from the airline email. Steward adds every leg with its seat. It keeps the pass with its flight.</dd></div>
      <div><dt>A file from another app</dt><dd>If another app shares or opens a pass or booking with Steward, Steward lists it first. Steward adds nothing and counts no flight until you tap Add.</dd></div>
    </dl>

    <h2>The flight sheet</h2>
    <p>Tap the slim card at the top of Flights. The sheet opens over the home screen. If there is a photo of your plane, it shows first. There is no second screen to go back from.</p>
    <dl class="rows plate">
      <div><dt>Seat, Aircraft, Distance</dt><dd>These are three tiles of the same size. Tap Seat to set or change it. Tap Aircraft for the photo of that very plane from Planespotters.net. The photo shows the name of the photographer and a link to the photo page. Before the airline names the plane, the sheet says when it will. Distance is for reading.</dd></div>
      <div><dt>The plane before yours</dt><dd>From 25 hours before the flight, a row shows where your plane comes from. Tap it for Your plane, below.</dd></div>
      <div><dt>Share, Directions, Stop following</dt><dd>Share opens Share ETA. Directions opens your maps app with the traffic right now. Stop following has a red color. The sheet asks once more before Steward stops. If a link is out, Stop sharing the live link shows. It ends the link at once.</dd></div>
      <div><dt>On the home screen</dt><dd>Before you fly, the home screen shows when to leave for the airport, then boarding, take off and landing. Each is a clock time on one timeline. It shows the weather where you land. After you land, it shows the bag belt. It shows Share arrival with Return flight. If you have a connection, it shows Next pass.</dd></div>
      <div><dt>Connections</dt><dd>If your next flight leaves from where this one lands, a Connecting flight card shows it. Tap the card to move to the next leg. If time is short, the card says Tight connection, or You may miss it.</dd></div>
      <div><dt>The live update</dt><dd>On a flight that you opened from its alert, tap Show the live update again. This brings back a live update that you swiped away.</dd></div>
    </dl>
    <p style="margin-top:12px">The details card ends with Local time at each airport. The times for boarding and doors are our estimate. The time of the airline always wins.</p>

    <h2>Your plane</h2>
    <p>Open the flight sheet and tap the row with the plane before yours. The screen has these parts, from top to bottom:</p>
    <dl class="rows plate">
      <div><dt>How this flight usually does</dt><dd>This shows how late the flight usually leaves and lands. It shows how often the flight was on time, 15 to 30 minutes late, 30 to 60 minutes late or over an hour late. It uses the flights of the last 90 days. If there are too few flights, it says Not enough history for this flight yet.</dd></div>
      <div><dt>Your plane</dt><dd>This shows the photo of the plane with its registration. Then it shows the type, the airline, its age, the seats and the engines. Airlines name the plane approximately a day before the flight. Until then, Steward shows when it starts to look.</dd></div>
      <div><dt>The plane before yours</dt><dd>Most delays start with the plane before yours. From 25 hours before the flight, Steward follows the plane that flies in before yours. It shows the turnaround. If the plane lands with too little time, it gives the delay risk.</dd></div>
    </dl>

    <h2>The live update on the lock screen</h2>
    <p>From 2 hours before departure, one live update shows your flight. It shows the gate and a countdown to boarding, take off or landing. It shows one bar for the whole trip. On Android 16 and newer, it also shows in the status bar as a small chip, for example B42, Board, +35 or Belt 7. The copy on the lock screen never shows your seat.</p>
    <p>Its buttons are Boarding pass and Share ETA. If you have a connection, one button is Next flight. The last button is Unpin. Show pass shows from boarding time, when Steward keeps a pass. Unpin or a swipe hides the update for that flight. To bring it back, tap Show the live update again on the flight screen.</p>

    <h2>Alerts</h2>
    <p>You get alerts for gate and terminal changes. You get alerts for delays of 15 minutes or more. You get alerts for take off and landing with the arrival gate, for the bag belt, and for your plane when it runs late.</p>
    <p>Reminders tell you when to check in, when to leave for the airport and when boarding starts. Settings, Alerts, groups them into four switches. Cancellations and diversions always come through. If an airline cancels a flight, Steward shows the other nonstop flights on the route in the next day, ready to follow.</p>

    <h2>The boarding pass</h2>
    <p>Open Boarding pass on a flight. Add the PDF or Wallet pass from the airline email, or a screenshot from the airline app. Steward reads the barcode and draws it again, sharp and at full brightness. The pass stays on this phone. If you have several legs, swipe for the others. Add to home screen makes a shortcut to your next pass.</p>
    <p>At boarding time, tap the live update. It opens the pass over the lock screen, without an unlock. Only the pass shows, nothing else. It shows only from 3 hours before departure until the plane leaves the gate. A swipe over the lock screen reaches only the pass for the flight you are at the airport for, never next week's. To turn this off, open Settings, Boarding pass.</p>
    <p>Steward seals passes on the phone with a key that only this phone holds. The pass screen never shows in a screenshot, a screen recording or the picture of the recent apps.</p>

    <h2>Share ETA</h2>
    <p>Share ETA sends a short message in the language of the phone. The message reads like a boarding card. It has the route and the day, and when the flight leaves and lands. It has the status (ON TIME, LATE, IN THE AIR, LANDED or CANCELLED). It has a line that fills as the flight goes.</p>
    <p>The message has a live link for the people who pick you up. The link has a card of the route, the times and the status. Chats show the card as a preview.</p>
    <p>The page opens in any browser, with no app and no account. It says in one sentence where the flight is. It draws the route with the plane on it. It gives the gate and terminal, and the arrival in the time of the reader. It keeps itself up to date.</p>
    <p>The page shows the flight only, never your seat or your name. It ends a few hours after you land. In the share sheet, Tell them again when I land gives you a Send that I landed note on arrival. Stop sharing the live link, in the flight sheet, ends the link at once.</p>

    <h2>On the home screen and in Quick Settings</h2>
    <dl class="rows plate">
      <div><dt>Next flight widget</dt><dd>It shows the countdown, gate and status of your next flight. To add it, open Settings, Widgets and tiles. Or touch and hold an empty spot on the home screen, tap Widgets and pick Steward.</dd></div>
      <div><dt>Boarding pass tile</dt><dd>A Quick Settings tile with your next pass, one tap away.</dd></div>
      <div><dt>Shortcuts</dt><dd>Touch and hold the Steward icon for Boarding pass, Share ETA and Add flight.</dd></div>
    </dl>

    <h2>Settings</h2>
    <p>The gear at the top of Flights opens Settings. It is one list of short rows. Each row has a title and one short line under it, and opens its own page. Back returns to the list where you left it. A question in Settings opens with a tap and shows its answer. The switches sit under it.</p>
    <p><strong>New in 1.43:</strong> Settings is tidier. About and Widgets and tiles have pages of their own. Privacy, Help and About are at the end.</p>
    <p><strong>New in 1.45:</strong> Text sizes are simpler and easier to read.</p>
    <p><strong>New in 1.49:</strong> Language names fit their tiles and never break inside a word.</p>
    <p><strong>New in 1.54:</strong> Units follow the region of your phone, not the language of the app. If you pick another app language, Temperature and Distance stay as they were.</p>
    <p><strong>New in 1.55:</strong> You can now buy flight packs in Google Play: 3 flights, 5 flights or 10 flights. A pack works with or without a plan. Pack flights never run out. With no plan, a pack turns Steward on for this phone.</p>
    <p><strong>New in 1.57:</strong> Animations rest when idle. The glow on a flight line breathes 3 times, then stops. Loading marks pause when the app is hidden. This saves battery. More apps is one row in Settings. It opens the list on its own page.</p>
    <p><strong>New in 1.58:</strong> Nothing shows through the buttons at the bottom of the screen. Icons stay readable in dark mode on every phone.</p>
    <p><strong>New in 1.62:</strong> A pack for one flight, Just one flight, sits next to the packs of 3, 5 and 10. It suits a single trip. The row shows once Google Play lists it for your account.</p>
    <p><strong>New in 1.64:</strong> A rare crash is fixed. It could happen when you left the app while a sheet or the date picker in Add a trip was open or closing.</p>
    <p><strong>New in 1.82 (2027-01-02):</strong> This is everything since 1.77. Steward has the look of our other apps: blue cards, clear icons and a bar at the bottom with Next, Trips and Timeline. The accent colours are gone. Timeline lists what changed on your flights, by day, and the history stays on your phone. On a tablet or a wide window, Timeline and the flight stand side by side. Keys, switches and drawers move on soft springs, and nothing moves when you turn animations off. Keys answer a tap a little beyond their edge. Ctrl and 1 to 3 open Next, Trips and Timeline, and Ctrl and 4 or Ctrl and comma open Settings. In Help, Save settings file keeps your look, language, units, alert switches and times in a plain text file, and Open settings file reads one back. It never holds trips, bookings, names, tickets or tokens. In Privacy, Lock boarding passes asks for your fingerprint or screen lock before a boarding pass opens. It is off until you turn it on. Trip alerts now show a count on the app icon. A language change shows on open screens at once.</p>
    <p><strong>New in 1.77 (2026-12-31):</strong> Check screens is now a key with an arrow, so you see that you can tap it. If the page of the airport shows your gate, Steward reads it and shows it large under the page. When you go back, the gate is on the main card, with the time it was read. Not every airport shows its gates online. Some do not allow an app to read their page. Then Steward only opens the page.</p>
    <p><strong>New in 1.76 (2026-12-30):</strong> Some airports give no gate in the flight data. Then the gate row says Check screens. Tap it, and the live board of the airport opens inside Steward. Steward looks for your flight number there and marks it, if the page lists it. Steward now also asks many airports directly for the gate, the belt and the plane. A new gate stands out in white.</p>
    <p><strong>New in 1.73 (2026-12-29):</strong> In the light look, the main card follows your accent colour. Before, it was blue with every accent. The weather where you land has a card of its own. The temperature is the title of that card.</p>
    <p><strong>New in 1.71 (2026-12-25):</strong> This is everything since 1.64. Steward has a new light look in clear blue and white. Done is blue everywhere. Look is a drawer with a picture of each look: Follow the phone, Light, Dark and Black. The accent colours are under them. Settings looks like our other apps. Each row has a title and one short line. Questions open with a tap, with simple switches below. A new page, How Steward works, shows in a moving picture how an alert reaches you. In Help, Self check shows if notifications, battery, server updates, push messages and alarms are fine. Share debug bundle makes one file for a bug report, with nothing private in it. Credits in About are bullets. A plan that you own shows its name and Unlocked. Thank you. In Add a trip, Follow flight stays off until the flight number reads right, and says what is missing. Not now on the alerts question closes it. If the server is busy, your plan no longer shows as ended. A flight that you stopped following stays removed. On a second phone, Plans does not guess if you have the monthly or the yearly plan, and Manage subscription opens Google Play.</p>
    <dl class="rows plate">
      <div><dt>Needs a fix</dt><dd>This shows only when Android holds something back. Each item is a step card with a Fix button: Notifications, Live updates on the lock screen (Android 16 and newer) and Exact timing (Android 12 and newer). When all is on, the list starts with Look.</dd></div>
      <div><dt>Look</dt><dd>Opens a drawer with four pictures: Follow the phone (light by day, dark at night), Light, Dark and Black. Black is true black for OLED. The accent colours of Steward are under them.</dd></div>
      <div><dt>Language</dt><dd>Pick the language that Steward speaks, or choose Follow the phone. The choice is only for Steward. The phone keeps its own language. The same choice is in Android Settings, Apps, Steward, Language.</dd></div>
      <div><dt>Your trips: Alerts</dt><dd>There are four switches. Before you fly has check in, when to leave, and boarding with your pass. Flight changes has a new gate, delays of 15 minutes or more, and a late plane. Take off and landing has the arrival gate and your bag belt. The last switch is Live on lock screen. Cancellations and diversions always reach you.</dd></div>
      <div><dt>Your trips: Leaving for the airport</dt><dd>Set Time to the airport and Be at the airport. From where I am uses a rough location on the day of travel. It stays on the phone.</dd></div>
      <div><dt>Your trips: Units</dt><dd>Temperature in °C or °F, for the weather where you land. Distance in km or mi, on each flight. Both start from the region of your phone.</dd></div>
      <div><dt>Your trips: Widgets and tiles</dt><dd>Opens a page where you add the Next flight widget and the Boarding pass tile.</dd></div>
      <div><dt>Your trips: How Steward works</dt><dd>A page with a moving picture of your flight, Steward's server and your phone, and how an alert reaches you.</dd></div>
      <div><dt>Boarding pass</dt><dd>Under the question What is the boarding pass for? sits one switch, Boarding pass. It shows the pass over the lock screen, only at the airport, without an unlock.</dd></div>
      <div><dt>Calendar</dt><dd>Under the question What do the calendar switches do? sit two switches. Read my calendar finds the flights that Gmail added. Add to my calendar writes each flight with its latest times, terminal and gate. The event that Gmail made keeps the booked times.</dd></div>
      <div><dt>Plan</dt><dd>The row shows your plan, or See plans. The page shows your plan, when it renews or ends, and the flights left this month. It has Change, Buy flights, Manage subscription and Restore purchase. If you have no plan, it has Subscribe. It has Access code for a code from Steward support.</dd></div>
      <div><dt>Privacy and data</dt><dd>It shows what Steward never does, and every permission it holds and why. Then it has Download my data and Delete my data.</dd></div>
      <div><dt>Help</dt><dd>Self check shows what is fine and what needs a look: notifications, battery, server updates, push messages and alarms. It has Check again and Copy result. User guide opens this guide. Report a bug or idea opens GitHub. Privacy policy opens the policy. Share debug bundle makes one text file with the app version, the phone model, which settings are on or off, counts, and when the background jobs last ran. It holds no flights, names, seats or typed text. Steward sends nothing by itself: the share sheet opens and you pick where the file goes.</dd></div>
      <div><dt>More apps</dt><dd>One row, More apps. It opens a page that lists our other apps with a short line each.</dd></div>
      <div><dt>About</dt><dd>The last row. It opens a page with the version, your plan since, Your data, Terms and the credits as bullets. It shows where the weather and the aircraft photos come from.</dd></div>
    </dl>

    <h2>Without a connection</h2>
    <p>Everything that Steward last heard stays on the phone. This includes your flights, gates, times, the boarding pass, your plane and the weather where you land.</p>
    <p>If the phone is offline, or Steward cannot reach its server, a red note stays at the top of every screen with times. The note says since when: "No connection since 14:05. Check the airport screens." The note goes away by itself when Steward hears from its server again.</p>

    <h2>The subscription</h2>
    <p>Steward is free to download. You need a subscription or a flight pack to use it. Every plan has every feature and covers every phone you have. Plans differ only in the number of flights you follow each month.</p>
    <dl class="rows plate">
      <div><dt>Steward</dt><dd>10 flights a month. 4.99 a month or 29.99 a year.</dd></div>
      <div><dt>Pro</dt><dd>30 flights a month. 9.99 a month or 59.99 a year.</dd></div>
      <div><dt>Unlimited</dt><dd>Unlimited flights. 19.99 a month or 99.99 a year. It is for personal and family use, with approximately 200 trips followed at once or 100 new flights a month.</dd></div>
    </dl>
    <p style="margin-top:12px">Prices are the listed ones in US dollars. Before you pay, Google Play shows your own price. New subscribers get 3 days free, one trial for each Google account. After the trial, the subscription starts unless you cancel in Google Play before the trial ends.</p>
    <p>A flight counts when you follow it. A connection on the same trip is free. This is a flight that leaves from where your last one landed, within 24 hours. A flight that another of your phones already follows is also free. If you remove a flight within an hour, Steward gives it back. The count starts again on the 1st.</p>
    <p>Flight packs are one time buys in Google Play: 1 flight for 1.49, 3 flights for 1.99, 5 flights for 2.69 and 10 flights for 4.99, or the price that Google Play shows in your country. You can buy a pack with or without a plan. Pack flights never run out. Without a plan, a pack turns Steward on for this phone with every feature. Each flight that you add uses one pack flight. With a plan, Steward uses the flights of the month first, then pack flights. When pack flights are used up, Steward watches the flights that you already added until they land. It stops at most 2 days after the last one leaves. Then your trips stay in the app as a read only list. If a subscription ends and no pack flights are left, your trips also stay as a read only list.</p>

    <h2>Privacy</h2>
    <p>Steward has no ads, no tracking, no analytics and no sign in. To watch a flight, Steward sends its server the flight number, the day and the seat you added. It also sends a push token, so that alerts can reach your phone.</p>
    <p>Steward reads your calendar on the phone. Only the flight number and day of a flight that you add leave the phone.</p>
    <p>Your boarding passes stay on your phone, sealed with a key that only it holds. From where I am uses a rough location on the day of travel. The location stays on this phone. Steward looks up a plane photo by the registration of the plane only, and only when you open it. The full <a href="privacy.html">privacy policy</a> says what Steward keeps and for how long.</p>

    <h2>Accessibility</h2>
    <p>Steward has light and dark looks, big text and TalkBack labels. Buttons are at least 48 dp. TalkBack reads travel day mode as one sentence.</p>
    </div>
""")

page("cookbook.html", "Cookbook", "Short Steward recipes: add a flight, read a boarding pass, share your ETA, switch units, follow a connection, see your plane, get the pass on the lock screen, keep flights in your calendar, change or cancel your plan, and delete your data.", f"""
    <div class="doc">
    <p class="lbl">Cookbook</p>
    <h1>Short recipes</h1>
    <p>Each recipe takes a few taps. Every recipe here needs a live subscription, except the plan recipes and the data recipes.</p>

    <h2>Add a flight by its number</h2>
    <ol><li>Tap the plus at the top of Flights.</li><li>Pick the day from the chips above the box, or tap Later for another day.</li><li>Type the flight number, for example OU 410. Then search.</li><li>Tap the flight to follow it.</li></ol>

    <h2>Add the flights in your calendar</h2>
    <ol><li>Open Settings. Under What do the calendar switches do?, turn on Read my calendar and allow the calendar.</li><li>Open Flights. Under Found in your calendar, tap Add, or tap Not mine.</li></ol>

    <h2>Add a trip from the booking email</h2>
    <ol><li>Open the booking email in Gmail, or the trip in the airline app.</li><li>Tap Share and pick Steward.</li><li>Steward lists the flights that it found. Add the flights that you take.</li></ol>

    <h2>Add a boarding pass</h2>
    <ol><li>Open the flight, then tap Pass.</li><li>Pick A screenshot, or A PDF or Wallet pass.</li><li>Steward keeps the pass with that flight, with its seat.</li></ol>

    <h2>Have the pass open over the lock screen</h2>
    <ol><li>Open Settings. Turn on the Boarding pass switch, under What is the boarding pass for?</li><li>From boarding time, tap the live update on the lock screen. Only the pass shows.</li></ol>

    <h2>Put your boarding pass in Quick Settings</h2>
    <ol><li>Keep your first boarding pass. On Android 13 and newer, Steward offers the tile once. Tap Add.</li><li>If you missed it, edit your Quick Settings tiles and drag in Boarding pass. It shows your next pass, one tap away.</li></ol>

    <h2>Share your ETA</h2>
    <ol><li>Tap the slim card, then tap Share.</li><li>Pick the app to send it with, or tap Copy live link. The message reads like a boarding card in your language. The chat shows a picture of the flight. The page follows the flight live in the time of the reader.</li><li>To end it early, tap the slim card, then tap Stop sharing the live link.</li></ol>

    <h2>Know when to leave for the airport</h2>
    <ol><li>Open Settings, Leaving for the airport. Set Time to the airport and Be at the airport.</li><li>For a guess from where you are on the day, turn on From where I am. The longer time wins.</li></ol>

    <h2>Change the language of Steward</h2>
    <ol><li>Open Settings, Language.</li><li>Tap a language, or tap Follow the phone to use the language of the phone. Back returns to Settings.</li></ol>

    <h2>Switch to miles or Fahrenheit</h2>
    <ol><li>Open Settings, Units.</li><li>Tap °C or °F for Temperature. Tap km or mi for Distance. Every distance in the app follows your choice.</li></ol>

    <h2>Follow a connection</h2>
    <ol><li>Add every leg of the trip. Or share the booking or boarding pass, so that Steward adds all the legs.</li><li>Open the first flight. The Connecting flight card shows the next leg and how much time you have.</li><li>Tap the card to open the next leg. Back takes you to the leg before.</li><li>After you land, tap Next pass to open the boarding pass for the next leg.</li></ol>

    <h2>See how your flight usually does</h2>
    <ol><li>Tap the slim card, then tap the row with the plane before yours.</li><li>At the top, you see how late the flight usually leaves and lands. Below, you see your plane. From 25 hours before the flight, you see the plane before yours.</li></ol>

    <h2>See a photo of your plane</h2>
    <ol><li>Tap the slim card, then tap the Aircraft tile. Or open the plane before yours for the photo with the age, seats and engines of the plane.</li><li>The photo shows with the name of the photographer. Tap the credit to open the photo page on Planespotters.net.</li></ol>

    <h2>Keep flights in your calendar</h2>
    <ol><li>Open Settings. Under What do the calendar switches do?, turn on Add to my calendar and allow the calendar.</li><li>Steward writes each flight with its latest times, terminal and gate. If you turn it off, Steward removes every event that it wrote.</li></ol>

    <h2>Find a gate that is missing</h2>
    <ol><li>On the main card, tap Check screens in the gate row. The page of the airport opens inside Steward.</li><li>Wait a few seconds. If the page shows your gate, Steward shows it large under the page.</li><li>Tap Back. The gate is on the main card now.</li><li>If Steward finds no gate, look for your flight on the page, or on the screens at the airport.</li></ol>

    <h2>Bring back the live update</h2>
    <ol><li>Open the flight.</li><li>Tap Show the live update again.</li></ol>

    <h2>Start your subscription</h2>
    <ol><li>Open Settings, Your plan. Tap Subscribe.</li><li>Pick Steward, Pro or Unlimited, then pick Monthly or Yearly.</li><li>Tap Try 3 days free. Google Play shows the price before you pay.</li></ol>

    <h2>Buy a flight pack</h2>
    <ol><li>Open Settings, Your plan. Tap Buy flights. The page opens on Pay once.</li><li>Pick Just one flight, or a pack of 3, 5 or 10 flights. Just one flight shows only when Google Play lists it for your account.</li><li>Pay in Google Play. Google Play shows the price before you pay. The flights are added at once and never run out.</li></ol>

    <h2>Change your plan</h2>
    <ol><li>Open Settings, Your plan. Tap your plan (Change).</li><li>Pick the plan and the period, then tap Switch to.</li><li>On a phone that did not make the purchase, Steward does not know if your plan is monthly or yearly. The key says Manage subscription instead. It opens Google Play, where you change the plan.</li></ol>

    <h2>Cancel your subscription</h2>
    <ol><li>Open Settings, Your plan. Tap Manage subscription.</li><li>In Google Play, tap Cancel subscription. Steward keeps working to the end of the time that you paid for.</li></ol>

    <h2>Use your plan on another phone</h2>
    <ol><li>Install Steward on the other phone. Sign in to Google Play with the account that bought the plan.</li><li>Open Settings, Your plan. Tap Restore purchase.</li></ol>

    <h2>Get a copy of your data</h2>
    <ol><li>Open Settings, Privacy and data. Tap Download my data.</li><li>Pick where to save the file. It is a JSON file.</li></ol>

    <h2>Delete your data</h2>
    <ol><li>Open Settings, Privacy and data. Tap Delete my data.</li><li>Tap Delete. Steward erases this phone from its server and removes the calendar events that it wrote. Then it clears the phone and closes.</li><li>This does not cancel your subscription. Cancel it in Google Play.</li><li>Packs that you bought with no plan stay with the record of this phone, so that you do not lose paid flights. That record holds no flight names.</li></ol>
    </div>
""")

page("runbook.html", "Runbook", "When something in Steward goes wrong: alerts that do not arrive, the live update, exact timing, calendar finds, boarding passes, plane photos, the subscription, restore purchase, refunds and how to delete your data.", f"""
    <div class="doc">
    <p class="lbl">Runbook</p>
    <h1>When something goes wrong</h1>
    <p>This page shows what you see, why it happens, and the taps that fix it. Most fixes start at the top of Settings. When Android holds something back, a Needs a fix card shows it with a Fix button. More answers are in the <a href="faq.html">questions</a>.</p>

    <h2>Alerts do not arrive</h2>
    <p>Alerts do not arrive for one of these causes. Notifications are off. An alert switch is off. The subscription has ended. Or the news was already known when you added the flight.</p>
    <ol><li>Open Settings. If a Needs a fix card shows Notifications, tap Fix and allow them.</li><li>Open the notification settings of Android for Steward. Make sure that these are not off or silent: Gate, delay and cancellation, Take off, landing and bags, and Check in, leave and boarding.</li><li>Open Settings, Alerts. Check the switch for that kind of alert.</li><li>Open Settings, Your plan. Without a live subscription, Steward gets no alerts at all. This includes cancellations.</li><li>Steward does not send a gate again if it was already given when you added the flight. It sends only a change. A second alert of the same kind replaces the first.</li></ol>

    <h2>The live update is not on the lock screen</h2>
    <p>The live update starts 2 hours before departure, for one flight at a time. It does not show for one of these causes. The switch is off. You unpinned it for that flight. Or Android does not allow it on the lock screen.</p>
    <ol><li>Open Settings, Alerts. Turn on Live on lock screen.</li><li>On Android 16 and newer, open Settings, Needs a fix. If it says Live updates are off for Steward, tap Fix and allow it.</li><li>If you unpinned it or swiped it away, open the flight and tap Show the live update again.</li><li>Make sure that the lock screen of the phone shows notifications.</li></ol>

    <h2>Leave now or boarding came a few minutes late</h2>
    <p>Exact timing is off. While the phone sleeps, Android can hold the reminder back.</p>
    <ol><li>Open Settings. In the Needs a fix card, tap Fix on Exact timing.</li><li>Allow Alarms and reminders for Steward, then come back.</li></ol>

    <h2>The pass asks me to unlock first</h2>
    <p>The Boarding pass switch in Settings is off, or it is not time yet. Over the lock screen, the pass shows only from 3 hours before departure until the plane leaves the gate. It shows only for that flight.</p>
    <ol><li>Open Settings. Turn on the Boarding pass switch.</li><li>For the pass of another day, unlock the phone and open the flight.</li></ol>

    <h2>I cannot take a screenshot of my pass</h2>
    <p>This is on purpose. The pass holds your name, booking code and barcode. The pass screen never shows in screenshots, screen recordings or recent apps.</p>
    <ol><li>Show the pass on the phone at the gate. Or use the pass from the airline to send it on.</li></ol>

    <h2>A shared pass or booking was not added</h2>
    <p>A file from another app waits for you. This way, nothing counts against your month by mistake.</p>
    <ol><li>On the add screen, tap Add next to the flight that Steward found.</li></ol>

    <h2>The calendar finds nothing</h2>
    <p>Steward reads only the flights that Gmail put into Google Calendar, from today on, and only with your OK.</p>
    <ol><li>Open Settings. Turn on Read my calendar and allow the calendar.</li><li>In the settings of Google Calendar, turn on Events from Gmail.</li><li>If Android does not ask again, Steward opens its app settings. Allow Calendar there.</li><li>Or add the flight by its number.</li></ol>

    <h2>The calendar found the wrong flight</h2>
    <p>The flight number or the day in the event did not match your trip.</p>
    <ol><li>Tap Not mine to hide it. It stays hidden for good.</li><li>Add the right flight by its number with the local departure day.</li><li>To stop calendar finds, open Settings. Turn off Read my calendar.</li></ol>

    <h2>A boarding pass will not read</h2>
    <p>Steward cannot find the barcode, or the pass is for another flight.</p>
    <ol><li>For a picture, use a sharper screenshot of the barcode.</li><li>If Steward says the pass is for another flight, add that flight first, or open the right pass.</li><li>If the gate scanner cannot read the barcode of Steward, use the pass from the airline.</li></ol>

    <h2>My trips say they are not watched</h2>
    <p>The subscription ended or has not started. Your trips stay in the app to read. Steward watches nothing.</p>
    <ol><li>Open Settings, Your plan, See plans. Subscribe again. Steward picks up where it left off.</li></ol>

    <h2>I paid but Steward is still locked</h2>
    <p>One of these is true. The purchase is on another Google account. Or the payment is pending. Or the phone has not asked Google Play yet.</p>
    <ol><li>Open the Play Store. Sign in with the account that bought the plan.</li><li>Open Settings, Your plan. Tap Restore purchase.</li><li>If it says your payment is pending, Steward turns on when Google Play clears it.</li></ol>

    <h2>Restore purchase says no subscription</h2>
    <p>The Google account on this phone has no Steward plan. A plan that you bought with another account restores from that account. Pack flights that you bought with no plan belong to the phone. They come back after a reinstall on the same phone. They do not come to a new phone. Write to support@zanoski.com for help.</p>
    <ol><li>Switch the Play Store to the account that bought the plan. Then tap Restore purchase again.</li></ol>

    <h2>It says this month's flights are used</h2>
    <p>Steward follows 10 new flights a month. Pro follows 30. Unlimited has no count. Connections on the same trip are free. Flights that another of your phones already follows are also free.</p>
    <ol><li>Tap Buy flights and buy 1, 3, 5 or 10 flights. Pack flights never run out.</li><li>Or tap See plans and move up a plan.</li><li>Or wait for the 1st, when the count starts again. Steward already gave back a flight that you removed within an hour.</li></ol>

    <h2>The subscription will not start</h2>
    <p>Google Play is not set up on this phone, Google Play is not reachable, or the phone is offline.</p>
    <ol><li>Open the Play Store once. Sign in.</li><li>Update the Play Store and get online. Then try again.</li></ol>

    <h2>Cancel the subscription or the trial</h2>
    <ol><li>Open Settings, Your plan, Manage subscription. Or open Play Store, your profile, Payments and subscriptions, Subscriptions, Steward.</li><li>Tap Cancel subscription. If you cancel a trial before the 3 days end, you pay nothing.</li></ol>

    <h2>Get a refund</h2>
    <p>Google Play takes the payment, so refunds follow the rules of Google Play.</p>
    <ol><li>Ask Google Play. Open your order history at play.google.com, find the Steward order and request a refund.</li><li>If Google sends you to the developer, write to <span class="mail">{MAIL}</span> with the order number.</li><li>A refund ends the plan. A cancel does not give a refund. A cancel keeps Steward on until the end of the time that you paid for.</li></ol>

    <h2>There is no photo of my plane</h2>
    <p>Not every plane has a photo on Planespotters.net. A plane shows only when the airline has named it, approximately a day before the flight.</p>
    <ol><li>If it says No photo of the plane's registration yet, tap Look on Planespotters.net to search for it there.</li><li>If it says Could not reach the photos, get online and try again in a moment.</li></ol>

    <h2>The widget is out of date</h2>
    <p>The widget redraws on alerts, on syncs and on the widget period of the system. Because of this, it can lag while the phone sleeps.</p>
    <ol><li>Open Steward once.</li><li>If it is still wrong, remove the widget and add it again.</li></ol>

    <h2>My access code does not work</h2>
    <p>Codes come from Steward support, for example for a review or after a problem. Each code works for a set number of phones and days.</p>
    <ol><li>Open Settings, Your plan, Access code. Type the code with or without the dashes. Letters can be small or capital.</li><li>If it says "That code is not right", check each letter. Codes never use 0, O, 1, I or L.</li><li>If it says "Used up or has ended", write to support@zanoski.com for a new code.</li><li>If it says "Already has a subscription", this phone already pays. It needs no code.</li></ol>

    <h2>A red note says No connection</h2>
    <p>The phone is offline, or Steward cannot reach its server. What Steward last heard stays on screen, with the time that it heard it.</p>
    <ol><li>Check Wi-Fi or mobile data. Airport Wi-Fi often needs its sign in page first. Open a browser.</li><li>If roaming is off abroad, turn on roaming for data, or join Wi-Fi.</li><li>The note goes away by itself when Steward hears from its server. Until then, check the airport screens for the gate.</li></ol>

    <h2>Delete my data</h2>
    <p>Steward has no account. The server keeps data for the phone that has the app.</p>
    <ol><li>If you want a copy, open Settings, Privacy and data. Tap Download my data first.</li><li>Open Settings, Privacy and data. Tap Delete my data, then tap Delete.</li><li>If you already uninstalled Steward, read <a href="delete.html">the deletion page</a>. Or write to <span class="mail">{MAIL}</span> with the number and day of a flight that you followed.</li><li>If you delete your data, this does not cancel the subscription. Cancel it in Google Play.</li><li>One thing waits until the end of the month. This is the number of flights that your plan counted this month. Steward wipes the flights themselves. This way, an erase does not start the month afresh.</li></ol>
    </div>
""")

page("faq.html", "Questions", "Answers to common questions about Steward: the subscription and trial, flights per plan, privacy, the calendar, boarding passes and the live update.", f"""
    <div class="doc">
    <p class="lbl">Questions</p>
    <h1>Questions and fixes</h1>

    <h2>Why is there no free version?</h2>
    <p>A paid flight data service watches every trip you follow, live, around the clock. Because of this, Steward is free to download, but you need a subscription or a flight pack to use it. There are no ads.</p>

    <h2>How does the free trial work?</h2>
    <p>New subscribers get 3 days free through Google Play, one trial for each Google account. If you do not cancel in Google Play before the 3 days end, the subscription starts and Google Play charges you.</p>

    <h2>What is the difference between the plans?</h2>
    <p>The plans differ only in the number of flights you follow each month: Steward 10, Pro 30, Unlimited with no count. Every plan has every feature and covers every phone you have.</p>

    <h2>What counts as a flight?</h2>
    <p>Each new flight that you follow counts once.</p>
    <p>A connection on the same trip is free. This is a flight that leaves from the airport where your last one landed, within 24 hours. It does not fly back to where that one left from. A flight that another of your phones already follows is also free. If you remove a flight within an hour, Steward gives it back. The count starts again on the 1st of each month.</p>

    <h2>What if I run out in a busy month?</h2>
    <p>Buy a flight pack: 1 flight for 1.49, 3 for 1.99, 5 for 2.69 or 10 for 4.99. Steward uses pack flights only after the flights of the month. They never run out. Or move up a plan.</p>

    <h2>Can I use Steward with flight packs and no plan?</h2>
    <p>Yes. A pack turns Steward on for this phone with every feature. Each flight that you add uses one pack flight. When they are used up, Steward watches the flights that you already added until they land. Then your trips stay as a read only list. Pack flights belong to the phone. A reinstall on the same phone keeps them. A new phone does not get them. Write to support@zanoski.com for help. If this phone buys a plan, its pack flights move onto the plan. If the plan ends for good, they move back to the phone.</p>

    <h2>Does Steward track trains?</h2>
    <p>Not in this version. Steward follows flights.</p>

    <h2>Do I need an account?</h2>
    <p>No. There is no sign in and no email. The subscription belongs to the Google account that bought it. Pack flights bought with no plan belong to the phone.</p>

    <h2>What leaves my phone?</h2>
    <p>The flight number, the day and the seat you added leave the phone. A push token also leaves it, so that alerts can reach you. Steward reads your calendar on the phone. Only the flight number and day of a flight that you add leave it. Your boarding passes stay on your phone, sealed. See the <a href="privacy.html">privacy policy</a>.</p>

    <h2>Does Steward read my email?</h2>
    <p>No. It reads the flights that Gmail put into your calendar, on the phone. If you share a booking email to Steward yourself, it finds the flight numbers and date in that text. It keeps nothing else.</p>

    <h2>Why does it want my location?</h2>
    <p>It asks only if you turn on From where I am. Then Steward can say when to leave from where you are. The location is rough. It is for the day of travel. It stays on this phone.</p>

    <h2>What happens when my subscription ends?</h2>
    <p>Your trips stay in the app as a read only list. Steward stops watching them. There are no live updates, no alerts and no new trips. If you subscribe again, Steward picks up where it left off.</p>

    <h2>Will I lose my boarding passes on a new phone?</h2>
    <p>Yes. Passes live only on the phone. Steward does not back them up. Add them again on the new phone.</p>

    <h2>Can I screenshot my boarding pass?</h2>
    <p>No. Steward keeps the pass screen out of screenshots, screen recordings and recent apps, because it holds your name, booking code and barcode. Over the lock screen, only the pass for the flight you are at the airport for shows.</p>

    <h2>Where does Usually leaves late come from?</h2>
    <p>It comes from how the same flight number did over the last 90 days. It is a guide, not a promise. The time of the airline always wins.</p>

    <h2>Why is the gate empty?</h2>
    <p>The airport has not given it yet. Steward says Gate soon. It tells you the moment the airport gives the gate. Close to departure, the row can say Check screens. Tap it to open the page of the airport. If the page shows your gate, Steward reads it for you, where the airport allows it.</p>

    <h2>Are boarding and door times exact?</h2>
    <p>No. The times for boarding and doors are our estimate. The time of the airline always wins.</p>

    <h2>Who sees my shared ETA?</h2>
    <p>Anyone with the link sees it. They see a card of the flight and a page that follows the flight live, in their own time. The page shows the flight only, never your seat or your name. It ends a few hours after you land. Stop sharing the live link, in the flight sheet, ends it at once.</p>

    <h2>Why do I not see the status bar chip?</h2>
    <p>The chip in the status bar is on Android 16 and newer. On older Android, the live update shows in the notification shade and on the lock screen.</p>

    <h2>How do I get a refund?</h2>
    <p>Google Play takes the payment, so refunds follow the rules of Google Play. The <a href="runbook.html">runbook</a> has the steps.</p>

    <h2>How do I delete my data?</h2>
    <p>Open Settings, Privacy and data. Tap Delete my data. If you do not have the app, read <a href="delete.html">the deletion page</a>.</p>
    </div>
""")

page("report.html", "Report a bug", "How to report a Steward bug or ask for a feature on GitHub, or by email.", f"""
    <div class="doc" style="max-width:none">
    <p class="lbl">Report</p>
    <h1>Report a bug or ask for a feature</h1>
    <p style="margin-top:16px">Did you find something broken, or do you have an idea? Tell us on GitHub. A free GitHub account is all you need.</p>
    <div class="cards">
      <div class="card plate"><h2 class="h3">Bug report</h2><p>Use this when something does not work, looks wrong or crashes.</p><a class="key filled" href="{REPO}/issues/new?template=bug_report.yml">Report a bug</a></div>
      <div class="card plate"><h2 class="h3">Feature request</h2><p>Use this when you want Steward to do something new.</p><a class="key tonal" href="{REPO}/issues/new?template=feature_request.yml">Ask for a feature</a></div>
    </div>
    </div>
    <div class="doc">
    <h2>Before you write</h2>
    <ul>
      <li>Search the <a href="{REPO}/issues">open issues</a> first. If your issue is there, add a thumbs up or a comment.</li>
      <li>Check the <a href="runbook.html">runbook</a> and the <a href="faq.html">questions</a>.</li>
      <li>Write one problem in each report. We fix it faster.</li>
    </ul>

    <h2>What helps</h2>
    <dl class="rows plate">
      <div><dt>App version</dt><dd>Open Android settings, Apps, Steward.</dd></div>
      <div><dt>Phone model and Android version</dt><dd>Open Android settings, About phone.</dd></div>
      <div><dt>Which screen</dt><dd>Flights, Add flight, the flight sheet, Your plane, the plane photo, the boarding pass, the live update, an alert, Self check, Settings, the plans page, or the widget.</dd></div>
      <div><dt>The flight</dt><dd>Write the flight number and day, if the bug is about one flight.</dd></div>
      <div><dt>Steps</dt><dd>Write what you did, one step in each line, so that we can do the same.</dd></div>
      <div><dt>Expected and actual</dt><dd>Write what you expected, and what happened.</dd></div>
      <div><dt>A picture or a recording</dt><dd>Add a screenshot or a short screen recording. Drag it into the form.</dd></div>
    </dl>
    <p style="margin-top:16px">Issues on GitHub are public. Before you attach a screenshot, crop or cover anything private. This includes your name, your seat, the barcode of a boarding pass and booking codes.</p>

    <h2>Other ways</h2>
    <p>If you have no GitHub account, or if the report is private, write to <span class="mail">{MAIL}</span> (<a href="mailto:{MAIL}">write an email</a>). In the app, open Settings, Help, Report a bug or idea.</p>
    </div>
""")

# Pages ported from the old site (privacy, terms, delete): src/<name>.body.html holds
# title, description, h1, lede, a line "@@@", then the body. Links are already the guide's own.
for _n in ("privacy", "terms", "delete"):
    _t, _d, _h, _l, _b = (D.parent / "src" / f"{_n}.body.html").read_text().split("\n", 4)
    _b = _b.split("@@@\n", 1)[1].strip()
    page(f"{_n}.html", _h, _d,
         f"""    <p class="lbl">Legal</p>
    <h1>{_h}</h1>
    <p class="lede">{_l}</p>
    <div class="doc">
{_b}
    </div>
""")

(D / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                               + "".join(f"  <url><loc>{u}</loc></url>\n" for u in PAGES) + "</urlset>\n")
