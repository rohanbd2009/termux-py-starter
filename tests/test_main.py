"""main.py-এর জন্য ইউনিট টেস্ট (শুধু stdlib unittest ব্যবহার করে)।"""

import importlib.util
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("starter_main", ROOT / "main.py")
main = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(main)


class CollectInfoTest(unittest.TestCase):
    def test_has_required_keys(self):
        info = main.collect_info()
        for key in ("app", "version", "python", "platform", "is_termux", "git_available"):
            self.assertIn(key, info)

    def test_platform_is_not_empty(self):
        self.assertTrue(main.collect_info()["platform"])

    def test_is_json_serialisable(self):
        json.dumps(main.collect_info(), ensure_ascii=False)


class FormatInfoTest(unittest.TestCase):
    def test_contains_app_name(self):
        text = main.format_info(main.collect_info())
        self.assertIn(main.APP_NAME, text)
        self.assertIn("Python", text)


class ParserTest(unittest.TestCase):
    def test_default_command_is_info(self):
        self.assertIsNone(main.build_parser().parse_args([]).command)

    def test_info_json_flag(self):
        self.assertTrue(main.build_parser().parse_args(["info", "--json"]).json)

    def test_loop_arguments(self):
        args = main.build_parser().parse_args(["loop", "--interval", "2", "--count", "3"])
        self.assertEqual(args.interval, 2.0)
        self.assertEqual(args.count, 3)


class SelftestTest(unittest.TestCase):
    def test_selftest_returns_zero(self):
        self.assertEqual(main.selftest(), 0)


class VersionTest(unittest.TestCase):
    def test_version_format(self):
        parts = main.VERSION.split(".")
        self.assertEqual(len(parts), 3)


if __name__ == "__main__":
    unittest.main()
