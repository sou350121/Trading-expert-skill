import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import daily_update as d


class EvidenceTests(unittest.TestCase):
    head = "9" * 40
    path = "foundations/test/sample.md"
    paper = (
        "# Test\n\n**TL;DR:** ①訓練至 2023。④檢索 78%，同配方另有差異。\n"
        + "\n" * 68
        + "## §3 · 數據層\n"
        "| Stage 2 適配 | US calls, up to 31 Dec 2023 | 2 samples |\n"
        "| 驗證（released model 選模） | 300 US calls from 2024 | 3763 questions |\n"
        "| 主測試 | 2025 to 2026 | 20323 calls |\n"
        "## §6 · 失效與隱含假設\n"
        "### 6.1 論文自述 limitations\n"
        "- 只用一個 training seed，未測穩定性。\n"
        "- **answer retrieval 衡量閱讀，不測經濟結果**，return is not tested here。\n"
        "## §7 · 對比\n"
    )

    def collect(self, doc):
        with patch.object(d, "source_git", return_value=doc.encode()) as git:
            result = d.gather(Path("."), self.head, [self.path])
            git.assert_called_once_with(Path("."), "show", self.head + ":" + self.path)
            return result

    def test_late_conditions_and_limits_bound_to_same_blob(self):
        row = self.collect(self.paper)["1"]
        self.assertIn("檢索 78%", row["excerpt"])
        for needle in ("31 Dec 2023", "300 US calls from 2024", "2025 to 2026", "不測經濟結果"):
            self.assertIn(needle, str(row))
        for part in row["support"]:
            self.assertIn(part["text"], self.paper.splitlines()[part["line"]-1])
        guide = d.render_guide(self.head, {"1": row}, {"1": "limits"}, False).decode()
        for n in (3, 73, 74, 75, 79):
            self.assertIn(f"/blob/{self.head}/{self.path}#L{n})", guide)
        self.assertNotIn("①訓練至 2023", guide)

    def test_missing_or_unsafe_sections_are_link_only(self):
        for doc in (self.paper.split("## §6")[0],
                    self.paper.replace("## §3", "## §2"),
                    self.paper.replace("## §6", "## §4"),
                    self.paper.replace("## §6", "~~~\n## §6") + "~~~\n",
                    self.paper.split("## §6")[0] + "## §6 · 限制\n- 待補。\n",
                    self.paper.split("## §6")[0] + "## §6 · 限制\n- [未測結果見此](https://bad.test)\n",
                    self.paper.replace("## §6", "## §6 · 限制\n## §6")):
            with self.subTest(doc=doc[-90:]):
                self.assertEqual(self.collect(doc), {"1": {"path": self.path}})

    def test_no_model_for_link_only_candidates(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            snapshot = {d.MANIFEST: json.dumps({"commit":self.head, "files":[
                {"path":self.path, "sha256":"a"}]}).encode()}
            (folder/d.MANIFEST).write_bytes(snapshot[d.MANIFEST])
            with patch.object(d, "snapshot", return_value=snapshot), patch.object(
                    d, "source_git", side_effect=[self.path.encode(), b"**TL;DR:** performance only"]):
                files, called = d.prepare(folder, folder, self.head, lambda _: self.fail("model called"))
            self.assertFalse(called)
            text = files[d.GUIDE].decode()
            self.assertIn(f"/blob/{self.head}/{self.path})", text)
            self.assertNotIn("performance only", text)

    def test_evidence_cannot_bleed_between_paths(self):
        documents = [self.paper.split("## §6")[0], self.paper[self.paper.index("## §6"):]]
        with patch.object(d, "source_git", side_effect=[doc.encode() for doc in documents]):
            rows = d.gather(Path("."), self.head, [self.path, "foundations/other.md"])
        self.assertEqual(len(rows), 2)
        self.assertTrue(all(set(row) == {"path"} for row in rows.values()))


if __name__ == "__main__":
    unittest.main()
