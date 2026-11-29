"""Ways to pay on Which card? (0.10.21): Apple Pay, tap, insert, online, Atome, KrisPay and CardUp, each costed the way
the bank sees it, and the best way named."""
from cards import web


def person(conn, cards):
    conn.execute("UPDATE people SET held_cards = %s, pay_method = 'mixed' WHERE id = 'alice'", (cards,))
    conn.commit()
    return conn.execute("SELECT * FROM people WHERE id = 'alice'").fetchone()


def shop(conn, name, mcc, channel="in_person", kris=None, atome=None):
    conn.execute("INSERT INTO merchants (slug, name, mccs, source, channel) VALUES (%s,%s,%s,'household',%s)",
                 (name.lower().replace(" ", "-"), name, [mcc], channel))
    if kris:
        conn.execute("INSERT INTO kris_merchants (name, key, mpd) VALUES (%s,%s,%s)", (name, name.lower().replace(" ", "-"), kris))
    if atome:
        conn.execute("INSERT INTO atome_merchants (slug) VALUES (%s)", (atome,))
    conn.commit()


def test_via_is_what_the_bank_sees():
    p = {"mcc": "5814", "pay": "mobile", "merchant": "TOAST BOX", "fcy": False}
    assert web.via(p, "atome") == dict(p, mcc="5999", pay="online", merchant="ATOME")
    assert web.via(p, "kris") == dict(p, pay="online", merchant="KRISPAY TOAST BOX")
    assert web.via(p, "cardup") == dict(p, mcc="7399", pay="online", merchant="CARDUP TOAST BOX")
    assert web.via(p, "tap") == dict(p, pay="tap")


def test_krispay_counts_the_card_and_the_shops_krispay_miles(pg):
    conn, ids = pg
    me = person(conn, ["uob_krisflyer_cc", "dbs_vantage"])
    shop(conn, "Toast Box", "5814", kris=1.0)
    p = {"mcc": "5814", "pay": "mobile", "fcy": False, "currency": "", "merchant": "Toast Box", "amount": None}
    rows = {r["way"]: r for r in web.compare_ways(conn, me, p, ["mobile", "kris", "cardup"], None, None, 1.0)}
    assert rows["kris"]["cards"] == ["KrisFlyer UOB Credit Card"] or "KrisFlyer" in rows["kris"]["cards"][0]
    assert rows["kris"]["miles"] == 3.0 + 1.0                         # 3 mpd on a Kris+ line + 1 KrisPay mile
    assert rows["kris"]["miles"] > rows["mobile"]["miles"]
    assert list(rows) [-1] == "cardup" and rows["cardup"]["cpm"] > 0  # CardUp last, its miles priced


def test_cardup_never_suggests_a_card_it_does_not_take(pg):
    conn, ids = pg
    me = person(conn, ["maybank_xl", "dbs_vantage"])
    p = {"mcc": "6513", "pay": "online", "fcy": False, "currency": "", "merchant": "RENT", "amount": 2000.0}
    up = web.compare_ways(conn, me, p, ["cardup"], 2000.0, None)[0]
    assert up["cards"] and "XL" not in up["cards"][0]
    assert round(up["fee"], 2) == round(2000 * float(web.config.number("cardup_fee")), 2)


def test_pay_page_has_a_check_button_and_names_the_best_way(pg):
    conn, ids = pg
    me = person(conn, ["uob_krisflyer_cc", "dbs_vantage"])
    shop(conn, "Toast Box", "5814", kris=1.0)
    _, empty = web.lookup(conn, {}, me)
    assert "<button>Check</button>" in empty
    _, body = web.lookup(conn, {"q": "Toast Box", "pay": "mobile"}, me)
    assert "How to pay here" in body and "value=kris" in body and "value=cardup" in body   # CardUp: chosen by hand only
    assert ">CardUp</b>" not in body                                  # a café is not a bill: not compared
    assert "value=atome" not in body                                  # Atome doesn't list this shop
    assert "Pay with <b>KrisPay</b>" in body
    _, chosen = web.lookup(conn, {"q": "Toast Box", "pay": "kris"}, me)
    assert "KrisPay is the best way to pay here" in chosen
    _, unlisted = web.lookup(conn, {"q": "Toast Box", "pay": "atome"}, me)   # not on Atome's list: back to the usual way
    assert "value=atome" not in unlisted


def test_api_lookup_lists_the_ways(pg):
    conn, ids = pg
    me = person(conn, ["uob_krisflyer_cc", "dbs_vantage"])
    shop(conn, "Toast Box", "5814", kris=1.0)
    out = web.api_lookup(conn, {"q": "Toast Box", "pay": "kris"}, me)
    ways = {w["way"]: w for w in out["ways"]}
    assert ways["kris"]["miles_per_sgd"] == 4.0 and "cardup" not in ways          # a café: CardUp not compared
    up = web.api_lookup(conn, {"q": "Toast Box", "pay": "cardup"}, me)              # unless asked for
    assert "cents_per_mile" in {w["way"]: w for w in up["ways"]}["cardup"]
    assert out["use"]["rate"] == 3.0


def test_cardup_is_compared_for_a_bill(pg):
    conn, ids = pg
    me = person(conn, ["uob_krisflyer_cc", "dbs_vantage"])
    shop(conn, "Town Council", "9399", channel="online")
    _, body = web.lookup(conn, {"q": "Town Council"}, me)
    assert ">CardUp</b>" in body and "a mile" in body
    if "none of your cards earns miles this way" in body:            # nothing free earns: CardUp is the way
        assert "No free way earns miles here" in body
