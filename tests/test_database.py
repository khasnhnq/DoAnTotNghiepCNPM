import sqlite3
import tempfile
import unittest

from datetime import datetime
from pathlib import Path
from contextlib import closing
from unittest.mock import patch

import database


class DatabaseTests(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.db_path = Path(self.temp_dir.name) / "test.db"

        self.patcher = patch.object(
            database, "DB_NAME", str(self.db_path)
        )

        self.patcher.start()
        self.addCleanup(self.patcher.stop)

        database.init_database()

    def query(self, sql, params=()):
        with closing(sqlite3.connect(self.db_path)) as conn:
            return conn.execute(sql, params).fetchall()

    def test_alert_table_exists(self):
        rows = self.query(
            "SELECT name FROM sqlite_master "
            "WHERE type='table' AND name='alerts'"
        )
        self.assertEqual(rows, [("alerts",)])

    def test_save_drowsy_alert(self):
        database.save_alert("DROWSY", 0.15, 0.20)

        rows = self.query(
            "SELECT event_type, ear, mar FROM alerts"
        )

        self.assertEqual(rows, [("DROWSY", 0.15, 0.20)])

    def test_save_yawning_alert(self):
        database.save_alert("YAWNING", 0.25, 0.65)

        rows = self.query(
            "SELECT event_type, ear, mar FROM alerts"
        )

        self.assertEqual(rows, [("YAWNING", 0.25, 0.65)])

    def test_alert_timestamp(self):
        database.save_alert("DROWSY", 0.15, 0.20)

        rows = self.query(
            "SELECT created_at FROM alerts"
        )

        timestamp = datetime.fromisoformat(rows[0][0])
        self.assertIsInstance(timestamp, datetime)

    def test_multiple_alerts(self):
        database.save_alert("DROWSY")
        database.save_alert("YAWNING")

        rows = self.query(
            "SELECT COUNT(*) FROM alerts"
        )

        self.assertEqual(rows[0][0], 2)

    def test_filter_by_event_type(self):
        database.save_alert("DROWSY")
        database.save_alert("YAWNING")

        rows = self.query(
            "SELECT COUNT(*) FROM alerts WHERE event_type=?",
            ("DROWSY",)
        )

        self.assertEqual(rows[0][0], 1)

    def test_database_initialization_is_repeatable(self):
        database.save_alert("DROWSY")
        database.init_database()

        rows = self.query(
            "SELECT COUNT(*) FROM alerts"
        )

        self.assertEqual(rows[0][0], 1)

    def test_optional_metrics(self):
        database.save_alert("DROWSY")

        rows = self.query(
            "SELECT ear, mar FROM alerts"
        )

        self.assertEqual(rows, [(None, None)])

    def test_database_indexes(self):
        rows = self.query("PRAGMA index_list(alerts)")
        names = {row[1] for row in rows}

        self.assertIn("idx_alerts_event_type", names)
        self.assertIn("idx_alerts_created_date", names)


if __name__ == "__main__":
    unittest.main()
