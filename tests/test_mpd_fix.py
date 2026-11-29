"""Miles per S$ set on a purchase (0.10.22): the card really gave this much at this shop; remembered for the shop,
learned for the card + shop type when two or more shops agree, and used by the valuation."""
from cards import pipeline, replay
from tests.test_card_quirks import wallet, line, D


def test_a_rate_set_on_a_purchase_counts_for_that_shop_on_that_card():
    fixes = {}
    pipeline.remember_fix(fixes, "SIA_SGP_SGD_SGD_ECOM", card="uob_krisflyer_cc", mpd=3, line_mcc="4511", was=1.2)
    ln = pipeline.fix({"merchant": "SIA_SGP_SGD_SGD_ECOM", "card_id": "uob_krisflyer_cc", "mcc": "4511"}, fixes)
    assert ln["mpd_fix"] == {"rate": 3.0, "src": "you", "was": 1.2} and not ln.get("fixed")
    assert "mpd_fix" not in pipeline.fix({"merchant": "SIA_SGP_SGD_SGD_ECOM", "card_id": "dbs_vantage"}, fixes)   # other card
    # saving the currency later keeps the rate; clearing the rate keeps the currency
    pipeline.remember_fix(fixes, "SIA_SGP_SGD_SGD_ECOM", currency="SGD")
    assert fixes["SIA ECOM"]["mpd"]["uob_krisflyer_cc"]["rate"] == 3.0 and fixes["SIA ECOM"]["currency"] == "SGD"
    pipeline.remember_fix(fixes, "SIA_SGP_SGD_SGD_ECOM", currency="SGD", card="uob_krisflyer_cc", mpd=None)
    assert "mpd" not in fixes["SIA ECOM"] and fixes["SIA ECOM"]["currency"] == "SGD"


def test_two_shops_that_agree_teach_the_card_and_shop_type():
    fixes = {}
    for shop in ("TOAST BOX", "YA KUN"):
        pipeline.remember_fix(fixes, shop, card="kf", mpd=2.4, line_mcc="5814")
    ln = pipeline.fix({"merchant": "KOPITIAM", "card_id": "kf", "mcc": "5814"}, fixes)
    assert ln["mpd_fix"] == {"rate": 2.4, "src": "learned", "shops": 2}
    assert "mpd_fix" not in pipeline.fix({"merchant": "KOPITIAM", "card_id": "kf", "mcc": "5812"}, fixes)   # other type
    one = {k: v for k, v in fixes.items() if k == "TOAST BOX"}
    assert "mpd_fix" not in pipeline.fix({"merchant": "KOPITIAM", "card_id": "kf", "mcc": "5814"}, one)    # one shop: not yet
    pipeline.remember_fix(fixes, "OLD CHANG KEE", card="kf", mpd=1.2, line_mcc="5814")                      # a shop disagrees
    assert "mpd_fix" not in pipeline.fix({"merchant": "KOPITIAM", "card_id": "kf", "mcc": "5814"}, fixes)
    pipeline.remember_fix(fixes, "OLD CHANG KEE", card="kf", mpd=None)
    fixes[pipeline.NOLEARN] = ["kf|5814"]                                                                   # switched off
    assert "mpd_fix" not in pipeline.fix({"merchant": "KOPITIAM", "card_id": "kf", "mcc": "5814"}, fixes)
    assert pipeline.fix({"merchant": "TOAST BOX", "card_id": "kf", "mcc": "5814"}, fixes)["mpd_fix"]["src"] == "you"


def test_the_valuation_uses_it_and_a_bonus_still_fills_its_limit():
    cid = "uob_krisflyer_cc"
    w, _, _ = wallet(cid)
    a = line(cid, 1, 100, merchant="SOMEWHERE ODD", mcc="5999")
    a["mpd_fix"] = {"rate": 3.0, "src": "you"}
    out, tot, _ = replay.run(w, [a], [cid], [cid])
    assert out[0]["actual"] == 300.0
    low = line(cid, 1, 100, merchant="TOAST BOX", mcc="5814")
    low["mpd_fix"] = {"rate": 0.5, "src": "you"}                                   # the bank gave less than the rules
    out, _, _ = replay.run(w, [low], [cid], [cid])
    assert out[0]["actual"] == 50.0 and not out[0].get("min_state")


def test_saved_from_the_purchase_page(pg, monkeypatch):
    from cards import cache, ingest, llm, spendweb, statements
    conn, ids = pg
    cid = "uob_krisflyer_cc"
    conn.execute("UPDATE people SET held_cards = %s WHERE id = 'alice'", ([cid],))
    monkeypatch.setattr(llm, "guess_mccs", lambda names, cands=None: {})
    statements.feed(conn, "alice", {"lines": [{"id": "1", "date": D(9).isoformat(), "card": cid, "merchant": "SIA_SGP_SGD_SGD_ECOM X",
                                              "amount": 137.0, "channel": "online", "mcc": "4511"}]})
    conn.commit()
    me = conn.execute("SELECT * FROM people WHERE id = 'alice'").fetchone()
    ln = cache.lines(conn, "alice")[0]
    spendweb.post_fix(conn, {"line": [ln["id"]], "cur": ["SGD"], "mcc": ["4511"], "mpd_shown": ["1"], "mpd": ["3"], "was": ["1.2"]}, me)
    assert cache.lines(conn, "alice")[0]["mpd_fix"]["rate"] == 3.0
    _, body = spendweb.lines_page(conn, {"month": "2026-10"}, me)
    assert "miles per S$ set by you" in body and "Your figure; the rules give 1.2" in body
    page = __import__("cards.setupweb", fromlist=["x"]).fixes_section(conn, me)
    assert "3 miles per S$ on KrisFlyer UOB" in page and "the rules gave 1.2" in page
    spendweb.post_fix(conn, {"line": [ln["id"]], "cur": ["SGD"], "mcc": ["4511"], "mpd_shown": ["1"], "mpd": [""]}, me)   # cleared
    assert "mpd_fix" not in cache.lines(conn, "alice")[0]
