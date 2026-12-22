# Changelog

## 0.10.25
- The weekly catalogue run tries a source again when it hits a database deadlock. Another job of the app starting at that moment applies the schema, which locks the same tables; the source was then marked failed until the next run.

## 0.10.24
- Kris+ shops: MainlyMiles' December 2026 post keeps the full list in a data block instead of a table, so the weekly catalogue run stopped with "only 14 Kris+ shops read". Both forms are read now.

## 0.10.23
- **Pay finds shops however their name is typed.** The shop list (about 4,700 shops from the public miles wiki) was searched for the exact letters typed, so "Fair Price" found nothing: the list writes it "NTUC Fairprice" and "FairPrice Xtra". Spaces, capitals and punctuation no longer count ("McDonald's" finds Mcdonalds, "7 eleven" 7-Eleven), the words can come in any order, and the closest whole-word names come first.
  - **Did you mean?** When nothing matches, near spellings are offered ("Fairpirce", "Starbuks", "Uniqclo").
  - "Which one?" shows each shop's type by name (5411 Grocery Stores…), and how many other types its outlets are filed under.
- **A new search after picking a shop is a new search.** After a shop was picked from "Which one?", the form kept that shop, so typing another name and pressing Check showed the first shop again. A new name now starts a new search. Changing how you pay still keeps the shop.
- The bot's shop and lookup answers use the same search.

## 0.10.22
- **Miles per S$ on a purchase.** "Fix this purchase" takes what the card really earned there, when the app's rules got it wrong. That purchase and every later one at that shop on that card count your figure. The purchase says "set by you", with what the rules gave beside it. Above the card's base rate it was a bonus, so it still takes its room from that bonus's monthly limit.
  - **Learned:** when two or more of your shops of one type say the same miles per S$ on one card, and none says another, the other shops of that type on that card get it too ("learned from 2 of your corrections"). Settings › Corrections lists the learned rates, each with a button to keep it to those shops only.
  - A correction that disagrees with the rules usually means a rule needs fixing. Settings › Corrections shows what the rules gave, so it can be passed on.
- **foodpanda lines written "FP*FOOD PANDA"** (with a space) are recognised as foodpanda. They earned DBS yuu's 0.14 base rate instead of the yuu-shop 2.78 (10 with the monthly target), and missed KrisFlyer UOB's food-delivery bonus. foodpanda also counts again as one of yuu's 4 different shops. Past purchases are valued again: the bank's rule didn't change.
- The DBS yuu rules are checked month by month in a new test: the S$800 card target and 4 different yuu shops for 10 mpd on the whole month, 2.78 otherwise, and the 28,800-point limit (S$822.86 at 10 mpd).

## 0.10.21
- Pay says how to pay, not only which card. Atome, KrisPay and CardUp are ways to pay beside Apple Pay, tap, insert and online. Atome and KrisPay show where they list the shop; CardUp shows always.
  - **What the bank sees:** each way is costed that way. Atome: its own shop type 5999, online, in 3 parts. KrisPay: an online payment under the shop's own type, plus the shop's KrisPay miles (KrisFlyer UOB pays 3 mpd on it). CardUp: its own shop type 7399, plus its fee (the CardUp fee on the App page). Cards CardUp doesn't take are never suggested for it.
  - **"How to pay here"** ranks every way with your best card for it (for the price, when one is entered) and names the best. Each row switches to that way. CardUp is listed last with what each mile costs, and is compared only for bills (utilities, telco, insurance, rent, education, medical, government and tax, condo fees) or a shop whose type isn't known.
  - The bot's lookup answer lists the same ways.
- Pay has a **Check** button beside the shop name; before, only the keyboard's Enter key started the search.
- Shop names written with underscores match their card rules. A Singapore Airlines booking shows as SIA_SGP_SGD_SGD_ECOM: the KrisFlyer UOB rule looks for SIA as a word, and an underscore counted as part of the word. So it earned the 1.2 base rate instead of 3 mpd. Underscores now read as spaces for every shop-name rule, and past purchases are valued again.
- A shop paid through PayPal (or Atome, KrisPay, Amaze, CardUp, ipaymy) is its own shop for saved answers. "PAYPAL *B1FLORIST" was saved as "Paypal", so a fix there applied to every PayPal purchase. The service in front is now skipped, and a word with a digit in it counts when it's mostly letters (B1FLORIST). Answers saved before still count, except one saved under a bare service name.

## 0.10.20
- Statement PDFs that open without a password are read. Many banks encrypt their PDFs with an empty password: it only restricts printing or copying, and any PDF viewer opens them without asking. The app tried only the saved passwords and never the empty one. So such a PDF in the drop folder went to failed/ as "password-protected", and on the Statements page it was refused unless a password was typed.
- A PDF set aside in failed/ because no saved password opened it goes back into the folder by itself once that could change: after a PDF password is saved, or after an update that opens PDFs better (this one). It is then read on the next run. Files that failed for another reason stay in failed/.

## 0.10.19
- Wealthfolio matches a new card to its account in more cases:
  - **Last 4 digits:** an account whose name carries the card's last 4 digits, as saved on Settings (for example "Credit card 4321").
  - **Bank name:** an account named only after the bank ("Citibank", "Citi card"), when the card is the one new card of that bank and only one unmatched account names it.
  - **Alert previews don't count:** a card's alert-mail and screenshot lines no longer make it look like a card that already has transactions.
- The import's counts say how many held cards still have no Wealthfolio account, on Settings and in the job's log. The log also says when an account was matched to a new card; before, it showed only the new, updated and removed counts.

## 0.10.18
- Wealthfolio picks up a card added later. Each import now lists Wealthfolio's accounts again; before, a new account showed only after "Save and test" was pressed on Settings. A held card with no account and no transactions yet is matched by itself to the account whose name plainly names it, for someone who already imports a card from Wealthfolio. Its purchases in the kept days come in on that run, earlier ones included. The import's counts say so, and Settings suggests the match too. An account saved as "not a card" is not matched to any card held at that time. Before, a card added after the first match had no suggestion at all and was matched only by hand.

## 0.10.17
- KrisFlyer UOB: a payment through Kris+ that shows on the card as KRISPAY (or "KRIS PAY", "KRIS +") earns the 3 mpd Singapore Airlines group rate. Only "KRIS+" and "KRISPLUS" were recognised, so these showed the 1.2 mpd base.
- A fix to the app's own reading of a card rule now applies to past purchases too. Before, any change to a rule in the card data started a new version from the day of the update, as if the bank had changed it, so purchases made earlier kept the wrong rate. A rule marked as a correction is now changed in place. Marked this way: KrisFlyer UOB's KrisPay fix, OCBC Rewards' Shopee fix and DBS Woman's World's CardUp change, so earlier KrisPay and Shopee purchases get 3 mpd and 6 mpd as well. A real change by a bank still starts a new version.
- The shops a card earns nothing at, by the name on the line, now count. They were in the card data but never applied: wallet and top-up services (EZ-Link, FlashPay, GrabPay top-ups, YouTrip, AXS, SAM, RazerPay, Shopee Pay, Singtel Dash) on the cards that use the common exclusions, and UOB PRVI Miles' own list (SPC, Shell, brokers and others). Reviewed against the banks' current terms first:
  - Amaze stays earning: it passes the shop through as "AMAZE*" plus the shop's name.
  - ipaymy stays earning on most cards: DBS and Maybank dropped their CardUp and ipaymy exclusions.
  - DBS Woman's World: CardUp and ipaymy get the base rate, no online bonus.
  - OCBC Rewards: CardUp and ipaymy are not on OCBC's exclusion list, so they earn the base rate.
  - UOB entries no bank document confirms (PayPal, SPC and Shell on cards other than PRVI Miles and Visa Signature) are kept for reference, not applied.
  - CardUp charges every payment under one code (7399), whatever is paid through it, so a CardUp line now always gets that code and is never read as rent or tax from its text or the shop list. DBS Vantage earns 1.4 mpd on all of it.
- Two copies of the app can run side by side (for example two replicas, so a lost node is not an outage). The schema update and the catalogue seed that run at every start now hold a database lock, so a second copy starting at the same time waits for the first instead of running the same statements beside it. Nothing else is held per copy that another copy could miss: the caches check the database, and uploaded statements keep their progress there. App-wide settings changed through one copy reach the other within 30 seconds.
- A payment alert mail for a card that was not set up yet (added to the wallet with its last 4 digits on Settings) was set aside for good, so a purchase made before the card was added never counted. When the saved last 4 digits change (or on the first mail check after this update), those set-aside alerts are read again (the mailbox is read 45 days back), and the payment lands on the new card.
- OCBC Rewards: a card payment on Shopee earns the 6 mpd promotion again (and 4 mpd after it). The app's shop list gives Shopee MCC 5262 for every Shopee purchase, and the card's rule refused MCC 5262, because OCBC excludes Shopee Pay "under MCC 5262". The rule now goes by the name on the line instead: Shopee Pay (SHOPEEPAY / SHOPEE PAY) gets no bonus, a card payment at Shopee does. Past Shopee lines are valued again with the new rule.
- Maybank XL Rewards is no longer suggested for CardUp payments: CardUp does not take the card. A card can now name the payment services that do not accept it (cards.json `not_accepted_by`); it then shows as earning nothing there, in the advice and in the replays.
- Fix a purchase: on the Transactions page each purchase has "Fix this purchase", with how it was paid, the currency it was charged in (S$, or THB, VND, USD and others, for cards that pay more in some currencies) and the shop type (MCC). The answer is saved for that shop and used for every purchase there, past and future, from any source, without changing the stored lines. For example, "SP RCH-LINJER LONDON" was read as foreign because of "LONDON"; set to S$ once, it stays S$. Settings › Corrections lists the corrected shops; each can be forgotten. It replaces the "How was this paid?" form on a purchase (the one-tap Check buttons stay).

## 0.10.16
- Screenshots: an alert can show the amount before a foreign transaction fee, while the bank's app shows the posted amount, about 1% more. A screenshot row now also matches a held line at the same shop (sharing a word of its name, not counting place names and company endings) on the same side, within 5 days and 4% (at least S$2). An alert matched that way takes the posted amount, and the `.txt` says what the alert said. An alert that arrives after such a screenshot row is skipped. An exact amount is still preferred.
- Screenshots: a date heading applies to the rows below it. Rows above the first visible heading (a screenshot cut off at the top) get no date and are skipped, instead of taking the date of a heading that belongs to them.

## 0.10.15
- Screenshots of a card's transaction list in the bank's app can be dropped in the person's drop folder (PNG, JPEG or WebP), for purchases the alert mails missed. The model reads each screenshot twice, once for the rows and once for the amounts alone. When the two disagree nothing is added and the file goes to `failed/` with a note. Pending rows, rows not in S$, rows dated after the screenshot and rows more than 120 days old are left out. "Today", "Yesterday" and dates without a year are worked out from the day the screenshot was saved.
- No double counting: each row is matched against the lines already held for that card (alerts, statements, earlier screenshots): the same amount on the same side within 3 days, closest date first, each held line used once. Two equal purchases on one day stay two, and an overlapping screenshot adds only its new rows. An alert mail that arrives later for a row a screenshot already added is skipped. A statement for the card and month hides screenshot rows the way it hides alerts.
- The card comes from the last four digits on the screenshot, else from four digits in the file name (for example `UOB 1234.png`). The file is moved to `done/` with a `.txt` saying, for each row, whether it was added, already there or skipped. A HEIC picture goes to `failed/` with a note to save it as PNG or JPEG.

## 0.10.14
- Pages open faster, most of all with a long purchase history. Checking whether the saved purchases had changed read every stored purchase each time, and a page did that up to six times (Wallet, Pay); it is now done once per page. The saved settings are read once per page too (Settings read them seven times), and a database connection used in the last 30 seconds is no longer tested before each page. Wallet goes from 22 database requests to 10, Pay from 14 to 11, Settings from 28 to 19.

## 0.10.13
- One card's purchases (Wallet's "that month" links) are listed newest first, like the full list, instead of oldest first; each purchase still shows how much of the bonus limit was used after it. Purchases on the same day are newest first too.

## 0.10.12
- `/healthz` answers `ok <version>` (e.g. `ok 0.10.12`) instead of `ok`, so a check can tell which version is running.

## 0.10.11
- Transactions: a purchase that earned the card's normal rate only because the card's minimum spend for its bonus wasn't reached in that period now says so, with the progress: "Base rate: the 4 miles per S$ Contactless + petrol + SimplyGo bonus needs S$1,000 of that spend on this card by 30 Nov. So far S$315 of S$1,000, S$685 more to go. Reach it and this purchase earns 62 miles", and a bar. The row in the list shows "S$685 more for the 4 per S$ bonus". The amount counts only the spend that counts toward that minimum (for UOB Visa Signature, its own kind of spend). Once the period has closed it says the bonus was not earned. A minimum that also needs purchases at named shops (DBS yuu) says how many shops are still to go.

## 0.10.10
- Online purchases are no longer counted as contactless when the bank's line does not say how they were paid. Grab app orders (GRB*, GRAB*) and Atome payments (ATOME*) read as online from their text, and Atome lines get Atome's own shop type 5999 (the model had guessed 6011, cash). For other shops the configured model says whether the shop sells only online, has shops you walk into, or is not known; fares, taxis, petrol, hotels, restaurants and bars count as paid on the spot, and so do shops the shop list knows as in-person. Only a shop the model calls online-only is counted as online; the line says "an online-only shop (AI guess)".
- Transactions: a purchase whose way of paying is a guess, on a card where online and contactless earn differently, at a shop not known to have stores, shows a Check badge with one-tap Online and In store buttons on the row. One tap saves the answer for that shop, the same as the "How was this paid?" choice. A To check filter lists only those purchases.

## 0.10.9
- Which card? shows what is already spent on each card this period: for the card to use, boxes with Spent, Left, Limit and the day the limit resets, and for a minimum spend, Spent and To go, each with a bar; for the next best cards, the same numbers on one line with a bar. Counted from the person's own transactions.
- The price box is a plain text box (no up and down arrows); Enter or leaving the box updates the answer. The miles for the price are shown big, with the price and the miles per S$ on a smaller line below.

## 0.10.8
- Which card? takes the price (optional). Each card then shows the miles that purchase earns: the part that fits the bonus limit left this period earns the bonus rate, the rest the card's normal rate, and the cards are ranked by miles earned. A purchase that reaches a card's minimum spend by itself counts as reaching it. When the best card's bonus limit runs out part way, a tip says how to split the bill with the next card. The bot API takes `amt` and answers `for_price` per card.
- Which card? says when Atome lists the shop (new catalogue step `atome` reads the shop list from atome.sg's own sitemap each week). With a price it compares paying in 3 Atome parts (charged as shop type 5999 online, one part a month, the next two in fresh bonus-limit months) with paying at once. The bot API answers `atome`. Atome changes the shop type: the panel says so (5999 online instead of the shop's own type), so a shop type a card excludes, such as schools, can still earn through Atome; without a price it compares the best rate through Atome with the best rate direct. Warnings where people report Atome not earning: UOB Preferred Visa, and education shops.
- Which card? says when the shop is on Kris+ and how many KrisPay miles per S$ it gives (new catalogue step `kris` reads MainlyMiles' monthly list of Kris+ earning shops). Kris+ keeps the shop's own type but the bank sees an online payment, so the panel rates your cards as an online payment, adds the KrisPay miles and compares with paying direct. The bot API answers `kris_plus`.

## 0.10.7
- Maybank World Mastercard: the bank's 10X TREATS Points shops (4 miles per S$) besides petrol: the listed golf clubs, Imperial Treasure, the Les Amis group restaurants, Valiram stores and Luxury Galleria at Resorts World Sentosa (capped at 50,000 points, counted per calendar month). 10X is never paid online, so it is matched for payments in a shop only, petrol included (new channel `in_store`). Read from the bank's card page on 14 Nov 2026.

## 0.10.6
- UOB Visa Signature: each S$1,000 minimum counts only its own kind of spend (foreign currency for the foreign bonus; taps, petrol and SimplyGo in Singapore dollars for the local one), as UOB's terms say. A foreign tap no longer counts toward the local minimum. Rule option `min_own`.
- Maybank Man Utd: the Selected Categories of the card's terms (medical, schools, hospitals, telecoms, rent and others) earn 0.4 miles per S$ in Singapore dollars and never a match-day bonus. A rule can now set a rate below the card's normal one (`sets_base`).
- OCBC Rewards: spend in the 6 mpd promotion uses up the 4 mpd bonus limit as well, since OCBC may count it toward the same 10,000 OCBC$ (`shares_cap`).
- Agoda and Kaligo bonuses that are paid only when booked through the bank's own link (Citi PremierMiles, UOB PRVI Miles) are shown on Which card? with that condition, but past spend counts at the normal rate (`link_only`).
- Shop-name lists from the catalogue find the name inside statement text ("COLD STORAGE - JELITA") instead of matching the whole text only. Lists stored by earlier versions are rewritten at the next start.

## 0.10.5
- DBS yuu Visa and DBS yuu American Express are hand-checked against DBS's own terms (updated 30 Oct 2026): 2.78 miles per S$ at yuu shops with no minimum; 10 miles per S$ in a calendar month with S$800 of eligible spend on the card and purchases at 4 different yuu shops; both draw on one bonus limit of 28,800 yuu Points (8,000 miles) a month; 0.14 miles per S$ elsewhere; DBS's exclusion list; Singapore only. Shop names now match the way they appear on statements (for example "COLD STORAGE - JELITA", "BUS/MRT").
- A minimum can now also ask for purchases at a number of different shops (`min_shops` in a rule's match). Wallet, Which card?, the summary and the alerts say how many shops are still needed and which ones are open.
- A higher tier can replace a lower one for the period once its target is met (`instead_of`), so two tiers that share one bonus limit are not both counted.

## 0.10.4
- Which card? no longer lists "Your usual places" under the search box.

## 0.10.3
- Renamed SG Miles Advisor. The repository is `quinneydavid/sg-miles-advisor` and the image is `ghcr.io/quinneydavid/sg-miles-advisor`; the old repository address redirects. An installation that names the old image keeps running on 0.10.2 until its compose file names the new one. No change to the data or the settings.
- README: the problem the app solves comes first, then what each part does.

## 0.10.2
The first version published on GitHub.
- With `CARDS_SINGLE_USER` (no login) the app answers only when it is opened as `127.0.0.1`, `localhost` or `[::1]`, or under a name listed in the new `CARDS_HOSTS` (comma-separated). Any other `Host` gets a 421. This stops a web page that points its own name at 127.0.0.1 (DNS rebinding) from reading the app. `/healthz` is not checked. A single-user deployment that is opened under another name (a proxy, a container name, a LAN address) must set `CARDS_HOSTS`.
- The picture search fetches only `http` and `https` addresses.
- Every page ends with one line: not financial advice, not affiliated with any bank or card issuer.
- The seeded sign-up offers (`recommended-cards.json`) state the offer only: who it is for, the fee, the minimum spend and the cost per mile by the app's own sum. An existing database keeps one row per offer; its wording is updated at the next start.
- `compose.yaml` names the published image (`ghcr.io/quinneydavid/sg-card-advisor`), so `docker compose up` needs no build, and has a health check for the app. `PGPASSWORD` in `.env.example` is empty and must be chosen.
- CI runs the tests on Python 3.12, where `pgserver` installs. `catalogue --only` help lists `seats` and `matches`.
- The README has screenshots, all of invented demo data. `tools/demo/screenshots.py` retakes them from a throwaway installation; `tools/demo/seed.py` loads the demo household and refuses anything but a fresh single-user installation on 127.0.0.1. Neither is in the image.
- App settings: the people in the list no longer touch each other.

## 0.10.1
- Compare shows every chosen card (up to 24, the person's own first) in a compact table that uses the whole window width; on a phone the kind of purchase stays in view while the cards scroll sideways. The rule behind a rate is in its tooltip.

## 0.10.0
- Flights is its own section: "Where can I go" lists every destination from Singapore for a cabin, one-way or return, for one to four people, against the miles on hand, with the month the rest would be earned and the next date with Saver seats; "Save for it" adds a flight to My flights (the former Flight goals page, moved here from Wallet).
- Cards: "My cards" beside "All cards", tick boxes on every card and a Compare page that puts two to eight cards side by side: what each earns for the usual kinds of purchase (best in each row shaded), fee, sign-up offer, programme.

## 0.9.1
- Match results are asked for every 10 minutes while a match day's result is pending (3 hours otherwise), so a win or draw shows soon after the final whistle.

## 0.9.0
Nothing needs a feeder any more.
- Points: the miles wallet is worked out in the app. Per programme the newer of the statement balance and a balance typed on the Points page, plus points earned since; the KrisFlyer account typed, from a statement, or kept current by AwardWallet (optional, the person's own Business API key on Settings). `/api/wallet` and `/api/summary` for bots.
- Match-day rates: card rules that pay more on a win or draw day now work, with results from football-data.org (optional key in App settings). Caps per match day and bonus days per month are honoured; a purchase on a day without a result yet is marked as possibly rising. The Pay page says how today stands.
- Dates with award seats: optional seats.aero key in App settings; the weekly run fills them (`catalogue --only seats`).
- Annual fees and their reversals are read from the person's own lines from any source; tested with Wealthfolio history.
- Wealthfolio notes may name the foreign currency: a remark that is exactly `USD 20.00`, or an alert remark with `estimated from USD 20.00`. The named currency wins over text detection, the foreign amount is shown, and estimated lines say "estimated, statement pending".
- Settings suggests the savings account for a boosted rate when one account's name fits.
- A feeder is optional everywhere: one that sent nothing for three days no longer speaks for the miles wallet, Settings shows when it last sent anything, and "Stop listening to the feeder" removes its token and what only it supplied.
- New: table `match_results`, column `people.feed_at`. Outside services the app may call, all optional: `api.football-data.org`, `seats.aero`, `business.awardwallet.com`.

## 0.8.3
- Advice is about miles: cashback cards are no longer suggested as a way to earn miles (rankings, better-card tips, "could have earned", Advisor, the bot answers). A cashback card the person holds still counts, and Settings has a switch to include cashback cards again (valued at 1.5¢ a mile).

## 0.8.2
- Catalogue: a card listed under both miles and cashback on the public wiki is one kind with one unit. Before, such a card was marked cashback while keeping its miles rules, so a 4 mpd rule was read as 4% (and valued at 2.67 mpd) in rankings and suggestions. Miles win when the card has any miles rule; the other unit's rows are left out.

## 0.8.1
- Points-conversion fees ("FFP CONVERSION FEE", "... CONVERSION FEE") and lines that start with "GST" are the bank's own charges, not purchases.
- The Wealthfolio history import keeps a month it reads again in step: a line that is gone upstream, or is now recognised as a bank charge, is removed.

## 0.8.0
- One source of transactions per card. Settings shows where each held card's lines come from (Wealthfolio, mail and
  statement files, or a feeder) and moves a card between them. The import paths and the feed respect the choice; where
  nothing is chosen the source is worked out from what is there. Someone who uses only mail and statement files sees
  nothing new to set.
- One clean-up for every source (`pipeline.py`). Wealthfolio lines, statement files, alert mails and feed lines go
  through the same steps, so the same text gives the same merchant, category, currency and online answer. Statement
  and alert lines now also recognise a purchase abroad from its text, and drop the bank's own charges.
- How a purchase was paid. A "How was this paid?" choice on each purchase is remembered for that shop and used for the
  open month and after. Order: the source, the saved answer, an online shop from the text, the usual way (Settings).
  Settings lists the remembered shops. The rating of a line now uses this, not only online or not.
- Statement closing day per card on Settings, filled from a statement file when one is read. A typed day is kept.
- Wealthfolio:
  - "Import history" reads everything older than the rolling window once, a month at a time, in the background, with
    progress, final counts and the oldest purchase found on the page; `wealthfolio --person ID --since DATE` or `--all`
    by hand. Safe to run again. A month in which a card already has lines from another source is left alone and listed.
  - The rolling import no longer removes any line for being older than the window, and no longer removes the lines of
    a card a feeder also sends: one source speaks for a card and month when lines are read.
  - The merchant is the activity's note; a remark after ` | ` is split off. A remark starting with `alert` marks an
    unconfirmed line; one naming a statement month gives a first estimate of the card's closing day.
  - Only credit-card accounts are suggested as cards when Wealthfolio types its accounts.
  - A savings account can be named for a card's balance-linked boost; its monthly average balance is worked out from
    the running balance on its activities. No further token scope is needed.
- Past months: a purchase made before a recorded rule change is valued with the rule of its time. The Spend pages say
  when past months are valued with today's rules instead.
- Flight-goal prices are loaded from the shipped Singapore Airlines chart by `seed` and by the weekly catalogue run
  (`--only awards`), so goals work without a feeder. A feeder's fresher rows (with seat dates) are kept for 30 days.
- Tests that need a database run on a throwaway Postgres (`pip install pgserver`); they are skipped where it is missing.

## 0.7.0
- Wealthfolio connection. On the Settings page a person enters their Wealthfolio address and a read-only access token,
  says which account is which card, and the app imports the purchases and refunds of those accounts. "Save and test"
  names what is wrong (address, token, scope). The import runs with `ingest`, or by hand with `wealthfolio`. It keeps a
  rolling window in step with Wealthfolio, skips a card a feeder already sends, and never writes to Wealthfolio.
- The line cache now notices a line that was corrected in place.

## 0.6.1
- `import-env --admin ID` also makes an existing person an admin, for deployments set up without opening the page.

## 0.6.0

Renamed sg-card-advisor and prepared for release; not published.

- Settings live in the app. The environment keeps only the database, the key source, the sign-in door and the drop
  folder path. An environment value still works as a starting value until the setting is saved in the app;
  `import-env` stores them all.
- Settings page: mailbox connection with provider presets, a connection test that says what failed, the time and
  counts of the last mail read, and setup steps written for the person's provider and banks.
- Gmail filter file download (`mailFilters.xml`) with one rule per bank the person holds a card from.
- Feeder and bot tokens are made on the Settings page, shown once and stored as a SHA-256 fingerprint.
- App settings page for admins: people, the model, Telegram messages, the catalogue run; test buttons for the model
  and for messages. The first person to open Settings becomes the admin.
- With an empty app, the first person the sign-in proxy names is added. `CARDS_PEOPLE` is optional.
- `ingest --every MINUTES`; the compose file runs it every 15 minutes.
- `catalogue --card ID --force` replace `TC_ONLY` and `TC_FORCE`.
- The catalogue run's User-Agent is the tool's name and repository address.

## 0.5.0

Prepared for release; not published.

- People come from `CARDS_PEOPLE`. Feed and bot tokens are `CARDS_FEED_TOKEN_<ID>` and `CARDS_BOT_TOKEN_<ID>`.
- `CARDS_SINGLE_USER` for one person without a login proxy.
- Data keys can be wrapped by a local key (`CARDS_KEY_FILE`, `CARDS_LOCAL_KEY`) as well as Vault Transit. Vault is
  used only when `VAULT_ADDR` is set; `VAULT_TOKEN` works outside Kubernetes.
- The model is used only when `LLM_URL` and `LLM_API_KEY` are set. No default endpoint.
- Telegram settings are `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`.
- `seed` no longer assigns held cards or a way of paying.
- Picture search runs only when `SEARX_URL` is set.
- Removed `CARDS_DEV_KEY` and `DEV_USER`.
- `compose.yaml`, `.env.example`, CI and release workflows.

Earlier versions (0.1 to 0.4.25) were private.
