"""Finding a shop on Which card? (0.10.23): spaces, capitals and punctuation do not count, a near spelling is offered,
and a new name typed after picking a shop is a new search."""
import time

from cards import web

NAMES = {"NTUC Fairprice": ["5411", "5542"], "FairPrice Xtra": ["5411"], "FairPrice Group Hawker Centre": ["5814"],
         "Fairmont Singapore": ["7011"], "Mcdonalds": ["5814"], "7-Eleven": ["5499"], "Don Don Donki": ["5311"],
         "Cold Storage": ["5411"], "Grab (Rides)": ["4121"]}


def setup(conn):
    for n, m in NAMES.items():
        conn.execute("INSERT INTO merchants (slug, name, mccs, source) VALUES (%s,%s,%s,'wiki')", (web.slugify(n), n, m))
    conn.execute("UPDATE people SET held_cards = %s WHERE id = 'alice'", (["dbs_vantage"],))
    conn.commit()
    web._SHOP_NAMES.update(n=-1)
    return conn.execute("SELECT * FROM people WHERE id = 'alice'").fetchone()


def names(rows):
    return [r["name"] for r in rows]


def test_spaces_and_punctuation_do_not_count(pg):
    conn, _ = pg
    setup(conn)
    rows, exact, near = web.find_shops(conn, "Fair Price")
    assert set(names(rows)[:2]) == {"FairPrice Xtra", "NTUC Fairprice"} and not exact and not near
    assert "Fairmont Singapore" not in names(rows)
    assert web.find_shops(conn, "ntuc fair price")[:2] == ([r for r in rows if r["name"] == "NTUC Fairprice"], True)
    assert names(web.find_shops(conn, "McDonald's")[0]) == ["Mcdonalds"] and web.find_shops(conn, "mcdonald's")[1]
    assert names(web.find_shops(conn, "7 eleven")[0]) == ["7-Eleven"]
    assert names(web.find_shops(conn, "donki")[0]) == ["Don Don Donki"]
    assert names(web.find_shops(conn, "storage cold")[0]) == ["Cold Storage"]   # words in any order


def test_a_near_spelling_is_offered(pg):
    conn, _ = pg
    setup(conn)
    t = time.time()
    rows, exact, near = web.find_shops(conn, "Fairpirce")
    assert near and not exact and {"NTUC Fairprice", "FairPrice Xtra"} <= set(names(rows))
    assert time.time() - t < 2
    assert web.find_shops(conn, "zzzzqqq") == ([], False, False)


def test_pay_page_finds_fair_price_and_a_new_search_is_new(pg):
    conn, _ = pg
    me = setup(conn)
    _, body = web.lookup(conn, {"q": "Fair Price"}, me)
    assert "Which one?" in body and "NTUC Fairprice" in body and "5411" in body
    _, body = web.lookup(conn, {"q": "fairpirce"}, me)
    assert "Did you mean?" in body
    _, body = web.lookup(conn, {"q": "NTUC Fairprice", "m": "h-ntuc-fairprice"}, me)
    assert "<b style='color:var(--fg)'>NTUC Fairprice</b>" in body
    # typed a new shop over the picked one: the old hidden shop id is ignored
    _, body = web.lookup(conn, {"q": "Cold Storage", "m": "h-ntuc-fairprice"}, me)
    assert "<b style='color:var(--fg)'>Cold Storage</b>" in body and "NTUC Fairprice</b>" not in body
    assert web.api_lookup(conn, {"q": "fair price xtra"}, me)["shop"]["name"] == "FairPrice Xtra"
    assert {s["name"] for s in web.api_shop(conn, {"q": "Fair Price"}, me)["shops"][:2]} == {"FairPrice Xtra", "NTUC Fairprice"}
