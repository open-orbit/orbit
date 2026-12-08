"""Regression checks for the independent XER measurement reader."""

import unittest
from collections import Counter
from decimal import Decimal
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "tools/staging-pilot/xer_check.py"
SPEC = spec_from_file_location("xer_check", SCRIPT)
XER_CHECK = module_from_spec(SPEC)
SPEC.loader.exec_module(XER_CHECK)


class XerMeasurementTests(unittest.TestCase):
    def test_calendar_dates_and_working_exceptions_are_distinct(self):
        self.assertEqual(
            XER_CHECK.nonworking_dates("Exceptions()((0||0(d|40101)())(0||1(d|40105)())))))"),
            {"40101", "40105"},
        )
        with self.assertRaisesRegex(ValueError, "outside the benchmark reader"):
            XER_CHECK.nonworking_dates("Exceptions()((0||0(d|40101)((0||0(s|08:00|f|10:00)())))))))")

    def test_equal_counts_do_not_hide_changed_lag_or_exception_date(self):
        predecessor, successor = ("p", "10"), ("p", "11")
        baseline = {
            "precedence": Counter({(predecessor, successor, "PR_FS", Decimal("1.5")): 1}),
            "calendars": {"c1": {"40101"}},
        }
        modified = {
            "precedence": Counter({(predecessor, successor, "PR_FS", Decimal("0")): 1}),
            "calendars": {"c1": {"40102"}},
        }
        self.assertEqual(XER_CHECK.differences(baseline, modified), {
            "precedence": {"missing": 1, "added": 1, "changed": 0},
            "calendars": {"missing": 0, "added": 0, "changed": 1},
        })
