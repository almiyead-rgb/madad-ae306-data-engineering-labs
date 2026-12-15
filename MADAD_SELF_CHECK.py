# Madad technical self-check. Paste this entire file into a Code cell after Day 3.
# It inspects the current workshop runtime, not a GitHub URL or someone else's project.
def madad_self_check(env=None):
    from collections import Counter
    from datetime import datetime, timezone
    import json
    from pathlib import Path

    e = globals() if env is None else env
    # These weights are from RUBRIC.md; checks needing process evidence are kept separate.
    manual = [
        (5, "Day 3 / watch: show zero new rows on the same checkpoint, with no Bronze growth."),
        (6, "Fresh-runtime reproducibility: show a clean CPU run from Setup through Day 3."),
        (2, "Your notebook text: explain why A16 is not a second Silver event."),
        (2, "Your notebook text: explain why E15 is in Silver but not in the 09:00 Gold snapshot."),
    ]
    results = []

    class Pending(Exception):
        pass

    def need(name):
        if name not in e or e[name] is None:
            raise Pending(f"Missing {name} in this runtime. Run the named lab cell first.")
        return e[name]

    def expect(ok, detail):
        if not ok:
            raise ValueError(detail)
        return 'Verified against the expected project evidence.'

    def check(tag, points, location, fix, parts):
        outcomes = []
        for part in parts:
            try:
                outcomes.append(("pass", part()))
            except Pending as exc:
                outcomes.append(("pending", str(exc)))
            except ValueError as exc:
                outcomes.append(("fix", str(exc)))
            except Exception as exc:
                # Keep pasted reports safe: do not dump raw data, paths, or a full traceback.
                outcomes.append(("pending", f"Could not complete this probe ({type(exc).__name__}). "
                                            "Run the named project cell and inspect its first error."))
        states = [state for state, _ in outcomes]
        earned = points if states == ["pass"] * len(parts) else points / 2 if "pass" in states else 0
        status = "PASS" if earned == points else "PARTIAL" if earned else "FIX" if "fix" in states else "NOT VERIFIED"
        results.append((tag, points, earned, status, location, fix, outcomes))
        print(f"Checked {tag}: {status}", flush=True)

    from functools import lru_cache

    def spark():
        return need("spark")

    def table(name, version=None):
        path = Path(need(name))
        if not path.is_dir():
            raise Pending(f"{name} does not exist in this runtime.")
        loader = spark().read.format("delta")
        return (loader if version is None else loader.option("versionAsOf", version)).load(str(path))

    @lru_cache(None)
    def collected(name, columns, version=None):
        return get_rows(table(name, version), columns, name)

    def get_rows(df, cols, label):
        missing = [x for x in cols if x not in df.columns]
        expect(not missing, f"{label}: required columns missing: {', '.join(missing)}.")
        values = df.select(*cols).take(101)
        expect(len(values) <= 100, f"{label}: exceeds the 100-row workshop fixture limit; check the input or duplicate writes.")
        return [tuple(x) for x in values]

    def history(name):
        from delta import DeltaTable
        path = Path(need(name))
        if not path.is_dir():
            raise Pending(f"{name} history is not present in this runtime.")
        return DeltaTable.forPath(spark(), str(path)).history(60)

    def bronze():
        return collected("BRONZE", ("source_file", "payload"))

    @lru_cache(None)
    def initial_lines():
        p = Path(need("fixture_path")) / "initial.jsonl"
        if not p.is_file():
            raise Pending("The initial input file is missing.")
        return p.read_text(encoding="utf-8").splitlines()

    def bronze_payload():
        raw = bronze()
        inputs = [p for f, p in raw if f == "initial.jsonl"]
        expect(bool(inputs), "Bronze contains no rows labelled initial.jsonl.")
        return expect(set(inputs) == set(initial_lines()), "Bronze raw payloads match the source; if this fails, retain the unedited JSON text from Day 1.")

    def provenance():
        raw = bronze()
        return expect(bool(raw) and all(f and p for f, p in raw), "Bronze rows carry non-empty source_file and payload; blank or missing provenance must be restored.")

    def initial_bronze_count():
        n = sum(f == "initial.jsonl" for f, _ in bronze())
        return expect(n == 12, f"Expected 12 initial Bronze arrivals; observed {n}.")

    def initial_source_count():
        n = len(initial_lines())
        return expect(n == 12, f"Expected 12 lines in initial.jsonl; observed {n}.")

    CREATED = [("O1",), ("O2",), ("O3",)]
    def etl():
        actual = sorted(collected("ETL_SAMPLE", ("order_id",)))
        return expect(actual == CREATED, f"ETL returned {actual}; expected O1, O2, O3 once each.")

    def elt():
        actual = sorted(get_rows(need("elt"), ("order_id",), "ELT result"))
        return expect(actual == CREATED, f"ELT returned {actual}; expected O1, O2, O3 once each.")

    Q = [("A11", "missing_key"), ("A12", "unknown_event_type"), ("A17", "unknown_warehouse")]
    SILVER = set("E01 E02 E03 E04 E05 E06 E07 E08 E09 E13 E14 E15".split())
    AUDIT = [("A10", "exact_replay"), ("A16", "exact_replay")]
    GOLD_COLS = ("snapshot_day", "order_id", "known_event_count", "was_shipped", "was_delivered", "warehouse_label", "order_age_min")
    D10, D11 = "2026-11-10", "2026-11-11"
    GOLD = [(D10, "O1", 2, 1, 0, "North", 120), (D10, "O2", 2, 1, 0, "South", 90),
            (D10, "O3", 1, 0, 0, "North", 60), (D11, "O4", 2, 1, 0, "South", 120),
            (D11, "O5", 2, 1, 0, "North", 5)]

    def quarantine_keys():
        actual = {i for i, _ in collected("QUARANTINE", ("arrival_id", "reason"))}
        return expect(actual == {i for i, _ in Q}, f"Quarantine arrivals: {sorted(actual, key=repr)}; expected A11, A12 and A17.")

    def quarantine_reasons():
        actual = sorted(collected("QUARANTINE", ("arrival_id", "reason")), key=repr)
        return expect(Counter(actual) == Counter(Q), f"Quarantine ID/reason pairs: {actual}; expected {Q}.")

    def silver_keys():
        a = collected("SILVER", ("event_id",))
        actual = Counter(r[0] for r in a)
        missing = sorted(SILVER - actual.keys())
        extras = sorted((str(k), n) for k, n in actual.items() if k not in SILVER or n != 1)
        return expect(not missing and not extras, f"Silver IDs missing={missing}; unexpected or repeated={extras}. Expected 12 unique IDs.")

    def exact_replays():
        a = collected("AUDIT", ("arrival_id", "reason"))
        return expect(Counter(a) == Counter(AUDIT), f"Replay audit: {a}; expected A10 and A16 as exact_replay, once each.")

    def gold_grain():
        a = [row[:2] for row in collected("GOLD", GOLD_COLS)]
        expected = [row[:2] for row in GOLD]
        return expect(Counter(a) == Counter(expected), f"Gold (date, order) keys were {sorted(a, key=repr)}; expected five unique snapshots.")

    def gold_dimension():
        a = [(x[0], x[1], x[5]) for x in collected("GOLD", GOLD_COLS)]
        wanted = [(x[0], x[1], x[5]) for x in GOLD]
        return expect(Counter(a) == Counter(wanted), "Gold must match the five expected order/warehouse labels, with no missing label or multiplied join row.")

    def cutoff_gold():
        from pyspark.sql import functions as F
        persisted = table("GOLD")
        expect("as_of" in persisted.columns, "Gold is missing its as_of timestamp.")
        timestamps = get_rows(persisted.select("snapshot_day", "order_id",
            F.col("as_of").cast("timestamp").cast("long").alias("as_of_epoch")),
            ("snapshot_day", "order_id", "as_of_epoch"), "Gold UTC cutoffs")
        expected = [(d, oid, int(datetime.fromisoformat(f"{d}T09:00:00+00:00").timestamp()))
                    for d, oid, *_ in GOLD]
        expect(Counter(timestamps) == Counter(expected),
               "A stored Gold as_of timestamp is not 09:00 UTC on its snapshot date. Check the saved cutoff, not only the feature values.")
        a = [x for x in collected("GOLD", GOLD_COLS) if x[0] == D10]
        wanted = [x for x in GOLD if x[0] == D10]
        return expect(Counter(a) == Counter(wanted), f"Published 09:00 Gold does not match the known answers; check O2/E15, O3/E06 and date {D10}.")

    def cutoff_live():
        feature = need("features")
        ev = table("SILVER")
        # One independently known result for each order, at two different cutoffs.
        cols = ("order_id", "known_event_count", "was_delivered")
        a = get_rows(feature(ev, D10).where("order_id IN ('O2','O3')"), cols, "09:00 features")
        b = get_rows(feature(ev, D10, clock="11:00:00").where("order_id IN ('O2','O3')"), cols, "11:00 features")
        return expect(Counter(a) == Counter([("O2", 2, 0), ("O3", 1, 0)])
                      and Counter(b) == Counter([("O2", 3, 1), ("O3", 2, 0)]),
                      f"At 09:00 got {a}; at 11:00 got {b}. Check both time comparisons; exact cutoff must be excluded.")

    def gate():
        from pyspark.sql import functions as F
        contract = need("shipment_contract")
        err = need("ContractError")
        ev = table("SILVER")
        contract(ev)  # Positive control: valid Silver must not fail.
        bad = ev.where("event_id = 'E02'").withColumns({
            "event_id": F.lit("CHECKER_BAD"), "event_type": F.lit("DELIVERED"),
            "event_ts": F.to_timestamp(F.lit("2026-11-10 07:55:00")),
        })
        try:
            contract(ev.unionByName(bad))
        except err as exc:
            return expect("delivery_before_shipment" in str(exc) and "O1" in str(exc),
                          "The gate ran but did not identify the intended O1 delivery-before-shipment failure.")
        raise ValueError("The gate accepted an independent delivery-before-shipment fixture.")

    def backfill():
        start = need("before")
        hist = history("GOLD").where(f"version = {int(start)+1}").select("operationParameters").take(1)
        if not hist:
            raise Pending("No targeted backfill version after the pre-failure snapshot. Run Day 2 failtest.")
        params = hist[0][0] or {}
        expect(D10 in str(params.get("predicate", "")), "The first Gold write after the gate is not scoped to 10 November.")
        old = collected("GOLD", GOLD_COLS, start)
        new = collected("GOLD", GOLD_COLS, start + 1)
        return expect(bool(old) and Counter(old) == Counter(new),
                      "Backfill did not restore the known good state; compare both dates before/after the targeted write.")

    def stream_sources():
        n = Counter(f for f, _ in bronze() if f != "initial.jsonl")
        return expect(n == Counter({"arrivals_01.jsonl": 2, "arrivals_02.jsonl": 3}),
                      f"Stream sources in Bronze: {dict(n)}; expected two and three arrivals in the named files.")

    def stream_state():
        cp = Path(need("checkpoint"))
        commits = cp / "commits"
        if not commits.is_dir():
            raise Pending("There are no checkpoint commits in this runtime.")
        metadata = cp / "metadata"
        if not metadata.is_file():
            raise Pending("No stream ID in this checkpoint. Run Day 3 watch using the same checkpoint path.")
        query_id = json.loads(metadata.read_text(encoding="utf-8")).get("id")
        expect(isinstance(query_id, str) and bool(query_id), "The checkpoint metadata has no valid stream ID.")
        records = {p.name for p in commits.iterdir() if p.name.isdigit() and p.is_file()}
        writes = history("BRONZE").where("operation = 'STREAMING UPDATE'").select(
            "operationParameters", "operationMetrics").collect()
        matching = {}
        for row in writes:
            params, metrics = row.operationParameters or {}, row.operationMetrics or {}
            epoch = params.get("epochId")
            if params.get("queryId") == query_id and epoch in records:
                n = int(metrics.get("numOutputRows", "0"))
                if n > 0:
                    matching[epoch] = n
        return expect(len(matching) == 2 and sorted(matching.values()) == [2, 3],
                      f"This specific checkpoint must match two Bronze Delta stream writes of 2 and 3 rows; "
                      f"found matching batch sizes {sorted(matching.values())}. Use the Day 3 checkpoint tied to Bronze.")

    def batch_silver():
        ref = need("reference")
        cols = ("event_id", "arrival_id", "order_id", "event_type", "event_time", "arrival_time")
        aa = Counter(collected("SILVER", cols))
        bb = Counter(get_rows(ref, cols, "independent batch reference"))
        return expect(aa == bb and len(aa) == 12, "Live Silver keys and canonical values must equal the independent batch reference (12 unique events).")

    def batch_gold():
        feature = need("features")
        ref = need("reference")
        a = Counter(collected("GOLD", GOLD_COLS))
        b = Counter(get_rows(feature(ref, D10).unionByName(feature(ref, D11)), GOLD_COLS, "batch reference Gold"))
        return expect(a == b == Counter(GOLD), "Batch and streaming Gold must equal each other and match all five independent reference rows.")

    def parity():
        feature = need("features")
        ev = table("SILVER")
        all_gold = collected("GOLD", GOLD_COLS)
        for date, oid in [(D10, "O2"), (D11, "O5")]:
            got = get_rows(feature(ev, date, oid), GOLD_COLS, f"single request for {oid}")
            expected = [x for x in all_gold if x[:2] == (date, oid)]
            expect(len(got) == 1 and got == expected, f"Bulk/single request mismatch for {oid} on {date}. Use one feature definition.")
        return "Single-request and bulk snapshots agree for O2 and O5."

    def quality_report():
        p = Path(need("ROOT")) / "run_report.json"
        if not p.is_file():
            raise Pending("run_report.json is missing; run the Day 3 reconciliation cell.")
        report = json.loads(p.read_text(encoding="utf-8"))
        names = ("bronze", "silver_unique", "quarantined", "replays", "gold_rows")
        observed = tuple(report.get(key) for key in names)
        live = (len(bronze()), len(collected("SILVER", ("event_id",))),
                len(collected("QUARANTINE", ("arrival_id",))), len(collected("AUDIT", ("arrival_id",))),
                len(collected("GOLD", GOLD_COLS)))
        return expect(observed == live == (17, 12, 3, 2, 5)
                      and report.get("batch_stream_match") is True and report.get("bulk_single_match") is True,
                      f"Report values={observed}; live tables={live}. Expected (17,12,3,2,5) and both parity results true.")

    checks = [
        ("T1.1", 5, "Day 1 / fixture → Bronze", "Write the original JSON text and preserve source_file; do not drop rows at ingestion.", [bronze_payload, provenance]),
        ("T1.2", 5, "Day 1 / fixture → source and Bronze", "Restore the original initial fixture and rerun Day 1; investigate duplicated or missing input rows.", [initial_source_count, initial_bronze_count]),
        ("T1.3", 5, "Day 1 / query → ETL and ELT", "Apply the same date and valid CREATED filters in both paths; count distinct order IDs.", [etl, elt]),
        ("T2.1", 6, "Day 2 / contract → Quarantine", "Keep one source arrival per rejected row with explicit contract reasons; then rerun the Day 3 materialization.", [quarantine_keys, quarantine_reasons]),
        ("T2.2", 6, "Day 2 / contract → Silver and replay audit", "Merge by event_id. Preserve the earliest valid arrival; identical business payload under the same ID is a replay.", [silver_keys, exact_replays]),
        ("T2.3", 5, "Day 2 / gold → grain and warehouse join", "Build one order per snapshot and join a dimension with one row per warehouse key.", [gold_grain, gold_dimension]),
        ("T2.4", 7, "Day 2 / gold → feature cutoff", "Filter event_ts AND arrival_ts strictly before the same UTC cutoff; check the later cutoff separately.", [cutoff_gold, cutoff_live]),
        ("T2.5", 6, "Day 2 / failtest → quality gate and Gold versions", "Detect delivery before shipment, keep Gold unchanged on failure, then use a date-scoped backfill.", [gate, backfill]),
        ("T3.1", 8, "Day 3 / watch → streaming input and checkpoint", "Load both files via readStream and writeStream to Bronze with the same persistent checkpoint.", [stream_sources, stream_state]),
        ("T3.3", 6, "Day 3 / reconcile → independent batch comparison", "Compare event IDs, canonical payload columns and all Gold fields, not just counts.", [batch_silver, batch_gold]),
        ("T3.4", 6, "Day 3 / reconcile → parity and report", "Use the shared feature function for both paths and regenerate run_report.json from the actual tables.", [parity, quality_report]),
    ]

    # The score is for the final workshop state, never for a half-finished runtime.
    missing_end_state = [name for name in ("ROOT", "spark", "quality", "reference") if e.get(name) is None]
    if e.get("ROOT") is not None and not (Path(e["ROOT"]) / "run_report.json").is_file():
        missing_end_state.append("run_report.json")
    if missing_end_state:
        return ("# Madad technical self-check — not scored\n\n"
                f"Missing live evidence: {', '.join(missing_end_state)}. "
                "Run Setup, Day 1, Day 2, and Day 3 through reconcile, then run this cell in the same CPU runtime. "
                "If a cell stops, fix its first error before scoring.")
    for args in checks:
        check(*args)

    covered = sum(item[1] for item in results)
    earned = sum(item[2] for item in results)
    reserve = sum(n for n, _ in manual)
    assert covered == 65 and covered + reserve == 80
    lines = [
        "# Madad technical self-check", "Checker revision: 2026-12-15 r2.",
        f"Run: {datetime.now(timezone.utc).isoformat(timespec='seconds')}",
        f"**Automatically verified technical points: {earned:g} / {covered}.**",
        f"**Trainer review: {reserve} additional technical points; not scored here.**",
        "Administrative points (20), attendance, and the final score out of 100 are not assessed here.",
        "This is a self-check of the currently running synthetic project, not an official grade or proof of the submitted commit.",
        "",
    ]
    for tag, pts, score, state, loc, fix, outcomes in results:
        lines.append(f"### {tag} · {loc} — {state} ({score:g}/{pts})")
        lines.extend(f"- {kind.upper()}: {detail}" for kind, detail in outcomes)
        if state != "PASS":
            lines.extend([f"- **Where:** {loc}", f"- **How to fix:** {fix}"])
        lines.append("")
    lines.append("## Evidence for your trainer (not scored by this cell)")
    lines.extend(f"- **{n} pts:** {item}" for n, item in manual)
    lines.extend(["", "Copy this report as printed into a new Colab Text cell at the end of your own notebook. "
                       "Fix any failures, rerun, then paste the new report and commit the updated notebook."])
    return "\n".join(lines)


print(madad_self_check())

