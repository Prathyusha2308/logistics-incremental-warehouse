"""Run two dbt batches and verify replay and hub metrics in a temporary copy."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import duckdb

with tempfile.TemporaryDirectory() as temp:
    project = Path(temp)
    for name in ('models', 'seeds'):
        shutil.copytree(name, project / name)
    for name in ('profiles.yml', 'dbt_project.yml'):
        shutil.copyfile(name, project / name)
    def build():
        subprocess.run(['dbt', 'build', '--profiles-dir', '.'], cwd=project,
                       env={**os.environ, 'DBT_SEND_ANONYMOUS_USAGE_STATS': 'false'}, check=True)
    build()
    with (project / 'seeds/events.csv').open('a') as seed:
        seed.write('4,S2,Irving,delivered,4\n')
    build()
    build()
    with duckdb.connect(str(project / 'warehouse.duckdb'), read_only=True) as db:
        rows = db.execute('select * from hub_metrics order by hub').fetchall()
        assert rows == [('Dallas', 2, 0), ('Irving', 2, 2)], rows
        for hub, events, deliveries in rows:
            print(f'{hub:8} events {"█" * events} {events} | delivered {deliveries}')
