import tempfile
import unittest
from pathlib import Path

from rename_core import apply_plan, build_plan, list_files, undo_rename


class RenameCoreTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        for name in ["报告A.txt", "报告B.txt", "notes.md"]:
            (self.dir / name).write_text("hi", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_prefix_suffix_and_find_replace(self):
        files = list_files(self.dir)
        plan = build_plan(files, prefix="2026_", suffix="_终版", find="报告", replace="周报")
        names = [p.dst.name for p in plan]
        self.assertEqual(names, ["2026_notes_终版.md", "2026_周报A_终版.txt", "2026_周报B_终版.txt"])

    def test_numbering_and_extension_kept(self):
        files = list_files(self.dir)
        plan = build_plan(files, start_num=1, num_digits=2)
        # 序号应递增，扩展名保持不变
        nums = [p.dst.stem.split("_")[-1] for p in plan]
        self.assertEqual(nums, ["01", "02", "03"])

    def test_no_overwrite_existing_file(self):
        # 目录里已有一个目标名文件，且不在待改名列表里
        (self.dir / "new_报告A.txt").write_text("keep", encoding="utf-8")
        files = [self.dir / "报告A.txt"]
        plan = build_plan(files, prefix="new_")
        self.assertEqual(plan[0].dst.name, "new_报告A_1.txt")
        apply_plan(plan)
        self.assertEqual((self.dir / "new_报告A.txt").read_text(encoding="utf-8"), "keep")

    def test_apply_and_undo(self):
        files = list_files(self.dir)
        plan = build_plan(files, prefix="bak_")
        done = apply_plan(plan)
        self.assertEqual(len(done), 3)
        self.assertTrue((self.dir / "bak_报告A.txt").exists())
        n = undo_rename(done)
        self.assertEqual(n, 3)
        self.assertTrue((self.dir / "报告A.txt").exists())

    def test_unchanged_files_skipped(self):
        files = list_files(self.dir)
        plan = build_plan(files)
        done = apply_plan(plan)
        self.assertEqual(done, [])


if __name__ == "__main__":
    unittest.main()
