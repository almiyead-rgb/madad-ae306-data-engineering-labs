# Check your results

Compare the same untouched synthetic fixture and **09:00 UTC** cutoff. Wall times vary. These are technical self-checks, not your final grade.

| Evidence | Day 1 | Day 2 | Day 3 |
| --- | ---: | ---: | ---: |
| Bronze raw arrivals | 12 | 12 | 17 |
| Silver unique valid events | — | 9 | 12 |
| Quarantined arrivals | — | 2 | 3 |
| Exact replay arrivals | — | 1 | 2 |
| Gold order-day snapshots | — | 5 | 5 |

- **Day 1:** the distinct valid CREATED orders on 10 November are O1, O2 and O3.
- **Day 2:** A11 is missing the event identifier. A12 has an unsupported event type. A10 is a new arrival of an identical event. The intentional bad fixture must print `delivery_before_shipment: O1`; the Gold version stays unchanged until the corrected backfill.
- **Day 3:** A17 has an unknown warehouse. A16 repeats E04 and is not a second Silver event. You ingest 2 and 3 new arrivals on the first run and 0 on replay with the same checkpoint.
- **Cutoff:** O3's E06 arrival is exactly 09:00 and is excluded. O2's E15 happened before 09:00 but arrived after it; it belongs to Silver and is excluded from the 09:00 snapshot. Both event time and arrival time must be **strictly before** the cutoff. At 11:00 O2 has three known events and is delivered.
- **Gold at 09:00 UTC:** Day 2: O1(2), O2(2), O3(1), O4(2), O5(1) known events. After Day 3, O5 changes to 2, all other counts stay the same. Independent batch ingestion and streaming must reconcile on event keys and Gold values. A bulk result and a single-order request must match exactly at the same cutoff.
