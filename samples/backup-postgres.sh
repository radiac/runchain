#!/bin/bash
# Dump postgres database
set -e
cd path/to/project

# For a docker compose project:
docker compose exec postgres pg_dumpall > ~/backup/postgres_dump.sql

# or for a direct container:
#docker exec postgres-container pg_dumpall > ~/backup/postgres_dump.sql

# or for a local installation:
#postgres pg_dumpall > ~/backup/postgres_dump.sql

