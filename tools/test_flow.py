"""Drive the slice the way a player would, asserting state after each action."""
import json
import sys
from playwright.sync_api import sync_playwright

URL = "http://localhost:8081/index.html"
SAVE = "dc.island.v1"
fails = []


def state(page):
    return json.loads(page.evaluate(f"localStorage.getItem('{SAVE}')"))


def check(label, cond, detail=""):
    print(("  ok   " if cond else "  FAIL ") + label + (" — " + detail if detail else ""))
    if not cond:
        fails.append(label)


def patch(page, fn):
    """Mutate the save then reload so the game picks it up."""
    page.evaluate(f"""() => {{
        const s = JSON.parse(localStorage.getItem('{SAVE}'));
        ({fn})(s);
        localStorage.setItem('{SAVE}', JSON.stringify(s));
    }}""")
    page.reload()
    page.wait_for_timeout(700)


with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 844, "height": 390})
    errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(URL)
    pg.wait_for_timeout(900)

    s = state(pg)
    check("boots with 6 dragons and 4 habitats", len(s["dragons"]) == 6 and sum(1 for h in s["habs"] if h["built"]) == 4)

    # farm: plant then harvest
    pg.click('#dock button[data-tab="farm"]')
    pg.wait_for_timeout(250)
    pg.click('#body button[data-act="plant"]')
    pg.wait_for_timeout(250)
    s = state(pg)
    check("planting writes a crop", bool(s["plots"][0].get("crop")), str(s["plots"][0]))

    patch(pg, "s => { s.plots[0].done = Date.now() - 1000; }")
    pg.click('#dock button[data-tab="farm"]')
    pg.wait_for_timeout(250)
    food_before = state(pg)["food"]
    pg.click('#body button[data-act="harvest"]')
    pg.wait_for_timeout(250)
    s = state(pg)
    check("harvest pays food and clears the plot", s["food"] > food_before and not s["plots"][0].get("crop"),
          f"food {food_before} -> {s['food']}")

    # feed a dragon to level it
    pg.click('#dock button[data-tab="hab"]')
    pg.wait_for_timeout(250)
    pg.click('#body button[data-act="feed"]')
    pg.wait_for_timeout(250)
    s = state(pg)
    check("feeding spends food and grants xp", s["food"] < food_before + 12 and s["dragons"][0]["xp"] > 0,
          f"food {s['food']} xp {s['dragons'][0]['xp']}")

    # breeding: two parents then an egg
    pg.click('#dock button[data-tab="breed"]')
    pg.wait_for_timeout(250)
    pg.click('#body button[data-act="pick"][data-id="a"]')
    pg.wait_for_timeout(250)
    pg.click('#body .card[data-act="setpick"]')
    pg.wait_for_timeout(250)
    pg.click('#body button[data-act="pick"][data-id="b"]')
    pg.wait_for_timeout(250)
    cards = pg.query_selector_all('#body .card[data-act="setpick"]')
    cards[1].click()
    pg.wait_for_timeout(250)
    gold_before = state(pg)["gold"]
    pg.click('#body button[data-act="breed"]')
    pg.wait_for_timeout(300)
    s = state(pg)
    check("breeding costs gold and starts a timer", len(s["breed"]) == 1 and s["gold"] == gold_before - 150,
          f"gold {gold_before} -> {s['gold']}")

    patch(pg, "s => { s.breed.forEach(b => b.done = Date.now() - 1000); }")
    pg.click('#dock button[data-tab="breed"]')
    pg.wait_for_timeout(250)
    pg.click('#body button[data-act="takeegg"]')
    pg.wait_for_timeout(300)
    s = state(pg)
    check("taking the egg starts incubation", len(s["eggs"]) == 1 and not s["breed"], str(s["eggs"]))

    patch(pg, "s => { s.eggs.forEach(e => e.done = Date.now() - 1000); }")
    pg.click('#dock button[data-tab="breed"]')
    pg.wait_for_timeout(250)
    pg.click('#body button[data-act="hatch"]')
    pg.wait_for_timeout(300)
    s = state(pg)
    check("hatching adds a dragon", len(s["dragons"]) == 7, f"{len(s['dragons'])} dragons")

    # shop: buy a habitat (top up first, the run is spent)
    patch(pg, "s => { s.gold = 5000; }")
    pg.click('#dock button[data-tab="shop"]')
    pg.wait_for_timeout(250)
    pg.click('#body button[data-act="buyhab"]')
    pg.wait_for_timeout(300)
    s = state(pg)
    check("buying a habitat builds it", sum(1 for h in s["habs"] if h["built"]) == 5,
          f"{sum(1 for h in s['habs'] if h['built'])} built")

    # collect gold from the island
    pg.click('#dock button[data-tab="hab"]')
    pg.wait_for_timeout(250)
    pg.click('#body button[data-act="collect"]')
    pg.wait_for_timeout(250)
    check("no page errors during the run", not errors, "; ".join(errors[:2]))
    b.close()

print("\n%d checks failed" % len(fails))
sys.exit(1 if fails else 0)
