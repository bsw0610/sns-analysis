#!/usr/bin/env python3
"""Regression tests for observed v1 sentiment-classification failure modes.

The collected posts are not published.  Sentences that came from a post were
replaced with synthetic ones that fire the same rules with the same score and
give the same v1 result.
"""

from __future__ import annotations

import csv
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import classify_sns_rule_based
from classify_sns_rule_based import classify_csv, classify_detailed


class SentimentClassifierRegressionTests(unittest.TestCase):
    CASES = [
        ("にせもんのシートつかまされた、ちくしょー", "不満・怒り"),
        ("ボンボンドロップシール買えた！かわいい！", "喜び・満足"),
        ("【交換】譲：クロミ 求：キティ 郵送希望", "交換・取引"),
        ("星柄とハート柄のシートと交換できますか？", "交換・取引"),
        ("星柄のシートは完売いたしました。次の入荷がありましたらお伝えします", "情報共有"),
        ("文具売り場にくま柄の新しいシート入荷してるよ", "情報共有"),
        ("この先ずっと星柄のシートを買える気がしないよ😭", "不満・怒り"),
        ("星柄のチャームはきっぱり諦めてる…😞", "不満・怒り"),
        ("くま柄のシートが欲し過ぎて夢の中でも並んだ", "欲望・執着"),
        ("くま柄の立体シール欲しい", "欲望・執着"),
        ("はじめての一枚を無事にゲットできた♡", "喜び・満足"),
        ("きちんと定価のまま買えて嬉しいな〜🥰", "喜び・満足"),
        ("粘着がよわくて腹立ってきた、こんなの許せない", "不満・怒り"),
        ("開店前の店先にシール待機の人だかりがある", "焦り・競争"),
        ("文具店の前にシールの行列ができていた", "焦り・競争"),
        # These examples were common false positives in v1.
        ("神社の帰りにボンドロの話をした", "中立"),
        ("子どもの頃は駄菓子屋に走っておまけシールを買った", "中立"),
        ("150円もしないなんて、どこの店より安い", "中立"),
        ("これが話題になっているぷっくりしたシールかぁ", "中立"),
        ("目立ちたい欲求が強い人に人気という話", "中立"),
        ("欲しくない", "中立"),
        ("かわいくない", "中立"),
        ("早起きして良かった 応援している選手 ボンボンドロップ", "中立"),
        ("星柄の台紙だけ科学館限定なのか😭", "不満・怒り"),
        ("三軒まわってもまだ見つけられない😭", "不満・怒り"),
        ("きょうも在庫は空振り、三軒目で心折れた", "不満・怒り"),
        ("RT @abc: このシールっていまも人気なの？ https://x.com/a", "中立"),
        ("シールを買いに明日は隣町まで出かける予定", "欲望・執着"),
    ]

    def test_observed_cases(self) -> None:
        failures = []
        for text, expected in self.CASES:
            actual = classify_detailed(text).primary
            if actual != expected:
                failures.append((text, expected, actual))
        self.assertEqual([], failures)


if __name__ == "__main__":
    unittest.main()


class SameFileGuardTests(unittest.TestCase):
    """Writing the output over the input truncated it before it was read."""

    def _corpus(self, directory: Path) -> Path:
        path = directory / "posts.csv"
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["post_id", "clean_text"])
            for index in range(20):
                writer.writerow([f"ID:{index}", "ボンドロ交換希望です"])
        return path

    def test_same_path_is_refused_and_the_input_survives(self) -> None:
        with tempfile.TemporaryDirectory() as name:
            source = self._corpus(Path(name))
            before = source.read_bytes()
            with self.assertRaises(ValueError):
                classify_csv(source, source, "clean_text")
            self.assertEqual(source.read_bytes(), before)

    def test_an_alias_of_the_input_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as name:
            source = self._corpus(Path(name))
            before = source.read_bytes()
            alias = Path(name) / "alias.csv"
            os.symlink(source, alias)
            with self.assertRaises(ValueError):
                classify_csv(source, alias, "clean_text")
            self.assertEqual(source.read_bytes(), before)

    def test_a_failed_run_leaves_the_previous_output_in_place(self) -> None:
        with tempfile.TemporaryDirectory() as name:
            directory = Path(name)
            source = self._corpus(directory)
            output = directory / "out.csv"
            classify_csv(source, output, "clean_text")
            good = output.read_bytes()

            calls = {"count": 0}
            original = classify_sns_rule_based.classify_detailed

            def failing(text: str):
                calls["count"] += 1
                if calls["count"] == 5:
                    raise RuntimeError("injected")
                return original(text)

            with mock.patch.object(classify_sns_rule_based, "classify_detailed", failing):
                with self.assertRaises(RuntimeError):
                    classify_csv(source, output, "clean_text")

            self.assertEqual(output.read_bytes(), good)
            self.assertEqual(list(directory.glob("*.part")), [])
