"""A source that hits a database deadlock is run again (0.10.25): another job starting beside it applies the schema."""
from contextlib import contextmanager
from unittest import mock

from psycopg.errors import DeadlockDetected

from cards import catalogue


def run_with(deadlocks):
    conn, calls = mock.MagicMock(), []

    def source(c, stats, today):
        calls.append(1)
        if len(calls) <= deadlocks:
            raise DeadlockDetected("deadlock detected")

    @contextmanager
    def connect():
        yield conn

    with mock.patch.object(catalogue, "SOURCES", {"wiki": source}), mock.patch.object(catalogue.db, "connect", connect):
        return catalogue.run(dry_run=True, only="wiki"), len(calls)


def test_deadlock_is_tried_again_then_reported():
    assert run_with(1) == (0, 2)
    assert run_with(9) == (1, 3)
