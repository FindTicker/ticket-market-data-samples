---
license: cc-by-4.0
pretty_name: Ticket Market Data Samples
language:
  - en
tags:
  - ticket-market-data
  - secondary-ticket-market
  - ticket-prices
  - ticket-sales-data
  - primary-vs-resale
  - live-events
  - concerts
  - sports
  - theater
size_categories:
  - 1K<n<10K
task_categories:
  - tabular-regression
configs:
  - config_name: events
    data_files: data/events.csv
    default: true
  - config_name: marketplace_prices
    data_files: data/marketplace_prices.csv
  - config_name: section_prices
    data_files: data/section_prices.csv
  - config_name: featured_event_sales_velocity
    data_files: data/featured_event_sales_velocity.csv
  - config_name: past_events
    data_files: data/past_events.csv
  - config_name: past_event_section_prices_daily
    data_files: data/past_event_section_prices_daily.csv
  - config_name: past_event_section_sales_daily
    data_files: data/past_event_section_sales_daily.csv
---

# Ticket Market Data Samples: Primary vs Resale Prices, Listings and Completed Sales

Real snapshots of the live event ticket market, from [Ticker](https://findticker.com/). Each file shows asking prices across major ticket marketplaces for upcoming US concerts, games, residencies and theater shows, how deep the listings were, how much of the primary house was left, and how fast completed resale purchases were moving.

Every number came from a real market reading. Nothing is modeled, smoothed or indexed. Every row carries the date it was read.

**License:** [CC BY 4.0](LICENSE). Use it for anything, including commercial work. Credit Ticker with a link to https://findticker.com/.

## What is in it

| File | Rows | One row is | Read |
|---|---:|---|---|
| `data/events.csv` | 80 | an upcoming headline event, with its cross-marketplace resale floor, Ticketmaster primary floor and seats on sale | as of Dec 14, 2026 |
| `data/marketplace_prices.csv` | 480 | an event on one marketplace: all-in floor, all-in median, before-fee prices, listings, tickets | as of Dec 14, 2026 |
| `data/section_prices.csv` | 477 | a priced Vivid Seats section across the eight featured events | as of Dec 14, 2026 |
| `data/featured_event_sales_velocity.csv` | 8 | a featured event's completed resale purchases and primary seats taken, split by marketplace | read Dec 16, 2026 |
| `data/past_events.csv` | 6 | a past US event: date, start time, venue and capacity | held Dec 12 to Dec 15, 2026 |
| `data/past_event_section_prices_daily.csv` | 5,892 | a Vivid Seats or StubHub section on one of the 7 days before a past event: tickets, listings, lowest, median and highest all-in asking price | daily, 7 days before each start |
| `data/past_event_section_sales_daily.csv` | 1,667 | a Vivid Seats or StubHub section with at least one completed sale on one of the 7 days before a past event: completed sales and the tickets in them | daily, 7 days before each start |

Coverage: 35 sports events (NFL, NBA, NHL, college football and basketball, UFC, WWE), 27 concerts and Las Vegas residencies, and 18 theater dates, scheduled from Dec 14, 2026 to Apr 4, 2027 at US venues.

Marketplaces: Vivid Seats, StubHub, SeatGeek, Gametime and Ticketmaster Resale on the resale side; Ticketmaster on the primary side.

## Sample: primary vs resale on eight upcoming events

All prices are all-in asking prices per ticket after marketplace fees (see Methodology for tax handling by marketplace). Read as of Dec 14, 2026.

| Event | Date | Venue | Ticketmaster primary floor | Cheapest resale floor | Resale / primary | Primary house taken | Vivid Seats listings |
|---|---|---|---:|---:|---:|---:|---:|
| Green Bay Packers at Chicago Bears | 2026-12-25 | Soldier Field, Chicago | $884.96 | $618 (Vivid Seats) | 0.70x | 100% | 945 |
| Backstreet Boys at Sphere | 2026-12-29 | Sphere, Las Vegas | $225 | $216.60 (SeatGeek) | 0.96x | 95.7% | 699 |
| NHL Winter Classic: Colorado Avalanche at Utah Mammoth | 2026-12-31 | Rice Eccles Stadium, Salt Lake City | $252 | $235 (Vivid Seats) | 0.93x | 95.7% | 432 |
| The Lion King in Los Angeles | 2027-01-10 | Pantages Theatre, Los Angeles | $54.25 | $69 (Gametime) | 1.27x | 56.7% | 380 |
| Gracie Abrams in Seattle | 2027-01-26 | Climate Pledge Arena, Seattle | $75.15 | $33.73 (SeatGeek) | 0.45x | 91% | 855 |
| Los Angeles Lakers at New York Knicks | 2027-01-30 | Madison Square Garden, New York | $338 | $360 (Ticketmaster Resale) | 1.07x | 94.2% | 783 |
| Hamilton in North Charleston | 2027-02-17 | North Charleston Performing Arts Center | $61.80 | $80 (Gametime) | 1.29x | 43.8% | 200 |
| Nickelback in Chicago | 2027-02-18 | United Center, Chicago | $98.57 | $102 (Gametime) | 1.03x | 94.9% | 811 |

Across the 80 events in `data/events.csv`, the median resale to primary ratio was 1.02, and 38 of them had a resale floor below the Ticketmaster primary floor. A primary house that is nearly gone does not mean resale trades above it.

## Sample: one game across every marketplace

Los Angeles Lakers at New York Knicks, Madison Square Garden, Jan 30, 2027. Snapshot as of Dec 14, 2026.

| Marketplace | Side | Lowest all-in | Median all-in | Lowest before fees | Listings | Tickets |
|---|---|---:|---:|---:|---:|---:|
| Ticketmaster | primary | $338 | $401.65 | $292 | 183 | 1,155 |
| Ticketmaster Resale | resale | $360 | $900 | $300 | 346 | 812 |
| Vivid Seats | resale | $397 | $850 | $294.45 | 783 | 2,576 |
| StubHub | resale | $397.63 | $783.65 | $337.50 | 3,784 | 11,549 |
| Gametime | resale | $404 | $659 | $350 | 287 | 1,414 |
| SeatGeek | resale | $413.19 | $845.02 | $345 | 3,473 | 9,982 |

Floors for the same game ran from $338 to $413.19 and medians from $401.65 to $900, depending on the marketplace. Fees change the order: Vivid Seats had the lowest resale price before fees but only the second lowest resale price all-in.

Inside the building the spread is wider. Vivid Seats priced 79 sections for this game, from $397 all-in in Section 414 to $6,845 all-in on Floor 10.

## Sample: completed sales velocity

Ticker has recorded **776,000+ completed resale sales** across more than 45,000 events. A completed sale is a real resale purchase (one completed order of one or more tickets), tracked separately from unsold listings and delistings.

Per event, split by marketplace, read live on Dec 16, 2026:

| Event | Vivid Seats completed sales, 7d | StubHub completed sales, 7d | StubHub reported tickets sold, 7d | Ticketmaster primary seats taken, 24h |
|---|---:|---:|---:|---:|
| Green Bay Packers at Chicago Bears | 38 | 143 | 495 | 0 |
| Backstreet Boys at Sphere | 39 | 58 | 235 | 50 |
| NHL Winter Classic: Avalanche at Mammoth | 36 | 15 | 111 | 435 |
| Los Angeles Lakers at New York Knicks | 7 | 35 | 80 | 39 |
| Gracie Abrams in Seattle | 10 | 38 | 67 | 9 |
| Nickelback in Chicago | 10 | 17 | 38 | 16 |
| The Lion King in Los Angeles | 0 | 1 | 8 | 10 |
| Hamilton in North Charleston | 1 | 2 | 3 | 43 |

The Winter Classic had 435 Ticketmaster primary seats leave open primary inventory in one day, more than the 111 tickets StubHub reported selling for it all week. The Packers and Bears game had 4 primary seats left and none taken that day, while StubHub reported 495 tickets sold in the week.

## Sample: the last week before six past events

`data/past_events.csv` lists six US events held Dec 12 to Dec 15, 2026, and two daily files hold their section prices and completed sales on Vivid Seats and StubHub for the 7 days before each start. Across the six events, the two marketplaces had 2,625 completed resale sales in that week, and 949 of them (36%) came in the last 24 hours (`data/past_event_section_sales_daily.csv`).

| Event | Date | Vivid Seats completed sales, 7d | StubHub completed sales, 7d | Share of sales in last 24h | Vivid Seats lowest all-in, day 7 to day 1 |
|---|---|---:|---:|---:|---:|
| The Eagles in Las Vegas | 2026-12-12 | 199 | 320 | 38% | $233 to $212 |
| Los Angeles Rams at San Francisco 49ers | 2026-12-13 | 214 | 713 | 28% | $197 to $209 |
| New York Knicks at Houston Rockets | 2026-12-14 | 173 | 277 | 40% | $33 to $36 |
| Gracie Abrams in Inglewood | 2026-12-14 | 61 | 229 | 46% | $31 to $15 |
| New York Rangers at New Jersey Devils | 2026-12-15 | 119 | 229 | 37% | $90 to $50 |
| Pentatonix in Austin | 2026-12-15 | 34 | 57 | 51% | $74 to $36 |

Over the week, the lowest all-in asking price fell by about half for Gracie Abrams, Pentatonix and Rangers at Devils, and rose for the NFL and NBA games (`data/past_event_section_prices_daily.csv`). StubHub section 121 at the Rams and 49ers game had the most completed sales of any section, 28 in the week (`data/past_event_section_sales_daily.csv`). `data/events.csv` lists Gracie Abrams and Pentatonix as upcoming events read Dec 14, 2026, so you can set that snapshot beside their daily section rows.

## Load it

```python
import pandas as pd

base = "data/"
events = pd.read_csv(base + "events.csv", parse_dates=["as_of", "starts_at_utc"])
markets = pd.read_csv(base + "marketplace_prices.csv")
sections = pd.read_csv(base + "section_prices.csv")
sales = pd.read_csv(base + "featured_event_sales_velocity.csv")

# one game on every marketplace, all-in first
game = markets[markets.event_id == "evz1vvx2cd1q"].sort_values("lowest_all_in_usd")
print(game[["marketplace", "market_side", "lowest_all_in_usd", "median_all_in_usd", "listings"]])

# events where resale trades under the primary floor
under = events[events.resale_to_primary_ratio < 1].sort_values("resale_to_primary_ratio")
print(under[["event_name", "local_date", "primary_lowest_all_in_usd",
             "resale_cheapest_all_in_usd", "resale_cheapest_marketplace"]].head(10))

# cheapest sections inside one venue
seats = sections[sections.event_id == "evz1vvx2cd1q"]
print(seats.nsmallest(5, "lowest_all_in_usd")[["section", "tickets", "lowest_all_in_usd", "median_all_in_usd"]])

# the last week before a past event: completed sales and the lowest asking price, day by day
past_sales = pd.read_csv(base + "past_event_section_sales_daily.csv")
past_prices = pd.read_csv(base + "past_event_section_prices_daily.csv")
game = "ev20qddxg80s"  # Los Angeles Rams at San Francisco 49ers
print(past_sales[past_sales.event_id == game]
      .groupby(["day_before_start", "marketplace"]).completed_sales.sum().unstack())
print(past_prices[past_prices.event_id == game]
      .groupby(["day_before_start", "marketplace"]).lowest_all_in_usd.min().unstack())
```

Check the files against `datapackage.json`:

```
python scripts/validate_csvs.py
```

## Schema

`data/events.csv`

| Column | Type | Meaning |
|---|---|---|
| `as_of` | datetime | Latest market reading used, at or before this UTC instant |
| `event_id` | string | Ticker event id. Open it at `https://findticker.com/events/{event_id}` |
| `event_name` | string | Event title |
| `performer` | string | Headliner, home team or show |
| `category` | string | `concerts`, `sports` or `theater` |
| `genre_or_league` | string | League or genre, blank when none applies |
| `local_date`, `local_time` | date, string | Date and start time at the venue |
| `starts_at_utc` | datetime | Start time in UTC |
| `venue_name`, `venue_city`, `venue_state`, `venue_capacity` | string, integer | Venue |
| `resale_cheapest_all_in_usd` | number | Lowest all-in resale asking price across Vivid Seats, StubHub, SeatGeek, Gametime and Ticketmaster Resale |
| `resale_cheapest_marketplace` | string | Marketplace holding that lowest all-in asking price |
| `vivid_seats_lowest_all_in_usd`, `vivid_seats_median_all_in_usd` | number | Vivid Seats all-in floor and median asking price |
| `vivid_seats_listings`, `vivid_seats_tickets` | integer | Vivid Seats listings and tickets on sale |
| `primary_face_low_usd`, `primary_face_high_usd` | number | Ticketmaster face price range before fees |
| `primary_lowest_all_in_usd` | number | Lowest Ticketmaster primary asking price after fees and Ticketmaster taxes |
| `primary_seats_on_sale` | integer | Ticketmaster primary seats still on sale |
| `primary_taken_pct` | number | Percent of the Ticketmaster primary house no longer on sale |
| `resale_to_primary_ratio` | number | Cheapest resale all-in divided by primary all-in |
| `resale_marketplaces_priced` | integer | Resale marketplaces with an asking price for the event |
| `ticker_url` | string | Event page on Ticker |

`data/marketplace_prices.csv`

| Column | Type | Meaning |
|---|---|---|
| `as_of`, `event_id` | datetime, string | Reading time and event |
| `marketplace` | string | `Vivid Seats`, `StubHub`, `SeatGeek`, `Gametime`, `Ticketmaster Resale`, or `Ticketmaster` |
| `market_side` | string | `resale` or `primary` |
| `lowest_all_in_usd`, `median_all_in_usd` | number | All-in floor and median asking price |
| `lowest_price_before_fees_usd`, `median_price_before_fees_usd` | number | The same before fees |
| `listings`, `tickets` | integer | Listings and tickets on sale |

`data/section_prices.csv`

| Column | Type | Meaning |
|---|---|---|
| `as_of`, `event_id`, `marketplace` | datetime, string | Reading time, event, marketplace (`Vivid Seats`) |
| `section` | string | Section name as the venue map names it |
| `tickets` | integer | Tickets on sale in the section |
| `lowest_all_in_usd`, `median_all_in_usd`, `highest_all_in_usd` | number | All-in asking prices in the section |

`data/featured_event_sales_velocity.csv`

| Column | Type | Meaning |
|---|---|---|
| `read_date`, `event_id`, `event_name`, `category`, `genre_or_league`, `local_date`, `venue_name`, `venue_city` | mixed | Event |
| `vivid_seats_completed_sales_24h`, `vivid_seats_completed_sales_7d` | integer | Completed Vivid Seats resale purchases |
| `vivid_seats_read_at` | datetime | When those counts were read |
| `stubhub_completed_sales_24h`, `stubhub_completed_sales_7d` | integer | Completed StubHub resale purchases |
| `stubhub_reported_tickets_sold_7d` | integer | Tickets StubHub itself reports as sold for the event |
| `stubhub_read_at` | datetime | When those counts were read |
| `ticketmaster_primary_seats_taken_24h` | integer | Ticketmaster primary seats removed from open primary inventory in the last 24 hours |
| `ticketmaster_sections_with_seats_taken_24h` | integer | Sections those seats came from |
| `ticker_url` | string | Event page on Ticker |

`data/past_events.csv`

| Column | Type | Meaning |
|---|---|---|
| `event_id` | string | Ticker event id. Open it at `https://findticker.com/events/{event_id}` |
| `event_name` | string | Event title |
| `performer` | string | Headliner or home team |
| `category` | string | `concerts` or `sports` |
| `genre_or_league` | string | League or genre, blank when none applies |
| `local_date`, `local_time` | date, string | Date and start time at the venue |
| `starts_at_utc` | datetime | Start time in UTC |
| `venue_name`, `venue_city`, `venue_state`, `venue_capacity` | string, integer | Venue |
| `ticker_url` | string | Event page on Ticker |

`data/past_event_section_prices_daily.csv`

| Column | Type | Meaning |
|---|---|---|
| `event_id` | string | Ticker event id, as in `data/past_events.csv` |
| `marketplace` | string | `Vivid Seats` or `StubHub` |
| `section` | string | Section name as the marketplace labels it |
| `day_before_start` | integer | 1 to 7. Day 1 is the 24 hours that end at the start time; day 7 is the 24 hours that begin 7 days before it |
| `read_at` | datetime | UTC time of the reading used: the last one at least 2 hours before that day ends |
| `tickets`, `listings` | integer | Tickets and listings on sale in the section |
| `lowest_all_in_usd`, `median_all_in_usd`, `highest_all_in_usd` | number | All-in asking prices per ticket in the section, after marketplace fees |

`data/past_event_section_sales_daily.csv`

| Column | Type | Meaning |
|---|---|---|
| `event_id` | string | Ticker event id, as in `data/past_events.csv` |
| `marketplace` | string | `Vivid Seats` or `StubHub` |
| `section` | string | Section name as the marketplace labels it |
| `day_before_start` | integer | 1 to 7, as in `data/past_event_section_prices_daily.csv` |
| `completed_sales` | integer | Completed resale purchases in the section that day. One purchase can cover several tickets |
| `tickets` | integer | Tickets in those purchases, counted where the purchase records its ticket count |

Blank means the marketplace had no reading for that field. It never means zero.

The full machine readable schema is in [`datapackage.json`](datapackage.json) (Frictionless Data Package).

## Methodology

- **All-in price** is the listed asking price per ticket after the marketplace's fees, as the marketplace shows it. Ticketmaster and Ticketmaster Resale all-in prices include the taxes Ticketmaster charges. Vivid Seats all-in prices are before taxes. For StubHub, SeatGeek and Gametime, tax treatment is not confirmed.
- **Snapshot files** use each marketplace's latest reading at or before `as_of`.
- **Event selection:** 80 upcoming headline US events across sports, concerts and theater with active primary and secondary listings. This is a sample, not the full market.
- **Completed sales** are real completed resale purchases on Vivid Seats and StubHub, recorded separately from unsold listings and delistings. One completed purchase can cover multiple tickets; in `data/featured_event_sales_velocity.csv`, Vivid Seats and StubHub order counts stay in separate columns and are never summed across marketplaces. StubHub's own reported ticket count is also kept separate because it counts tickets rather than orders.
- **Primary seats taken** is a primary-market inventory measure, distinct from resale completed sales: it counts Ticketmaster primary seats removed from open primary inventory between seat-map readings.
- **Section prices** cover Vivid Seats sections for the eight featured events.
- **Past-event daily files** use 24-hour days counted back from each start time: day 1 ends at the start, and day 7 begins 7 days before it. Prices use the last reading at least 2 hours before each day ends (`read_at`, UTC). A Vivid Seats completed sale counts in the day it happened; a StubHub completed sale counts in the day that holds the end of the window in which Ticker recorded it. The files keep Vivid Seats and StubHub on separate rows; the 2,625 total in the sample above adds the two.
- **IDs** are Ticker public ids. Each one opens the live event page at `https://findticker.com/events/{event_id}`.

## Live data

These files are fixed samples. Full historical price series, percentile distributions, section-level pricing across all events, individual completed sales by section and row, and live updates across 245,000+ upcoming events (1.18M+ tracked) on 9 resale marketplaces and 3 primary markets are available in the Ticker app, API and MCP server:

- Ticker: https://findticker.com/
- Connect Ticker to Claude or any MCP client: https://findticker.com/docs/mcp

## Cite

```
Ticker (2026). Ticket Market Data Samples: Primary vs Resale Prices, Listings and Completed Sales
(Version 2026.12.18) [Data set]. CC BY 4.0. https://github.com/FindTicker/ticket-market-data-samples
```

```bibtex
@misc{ticker_ticket_market_data_samples_2026,
  author       = {{Ticker}},
  title        = {Ticket Market Data Samples: Primary vs Resale Prices, Listings and Completed Sales},
  year         = {2026},
  version      = {2026.12.18},
  howpublished = {\url{https://github.com/FindTicker/ticket-market-data-samples}},
  note         = {CC BY 4.0. Live data: \url{https://findticker.com/docs/mcp}}
}
```

Attribution line for charts and articles: `Data: Ticker (findticker.com), CC BY 4.0`.
