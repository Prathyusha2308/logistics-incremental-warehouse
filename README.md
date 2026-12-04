# Logistics Incremental Warehouse

Model one row per shipment event with dbt and DuckDB. A monotonically increasing ingestion sequence controls the incremental load, and event ID is the merge key. The hub view summarizes event and delivery counts.

Use Python 3.12 or later. From this directory, activate a virtual environment and run:

```sh
python -m pip install -r requirements.txt
python verify.py
```

The verifier builds from three events, appends a fourth and rebuilds, then replays the batch. It runs five dbt data tests on each build and asserts the final hub totals.

```text
Dallas   events ██ 2 | delivered 0
Irving   events ██ 2 | delivered 2
```

![Dallas has two events and zero deliveries. Irving has two events and two deliveries.](docs/sample-hub-metrics.png)

Chart calculated from the seed and the verifier’s appended event, then checked against the expected hub totals above.

A delivery can have an old business timestamp and still load when it arrives with a newer ingestion sequence. Historical changes at or below the watermark require a full refresh. The demo assumes a serialized load and stable integer sequence values.
