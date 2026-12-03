"""배포 CSV를 읽어 과제의 네 가지 기준을 검증한다."""

import pandas as pd

from analysis import 데이터_폴더, 반별평균, 정제


본 = 정제(pd.read_csv(데이터_폴더 / "scores_2026.csv", encoding="utf-8", dtype={"학번": str}))
미니 = 정제(pd.read_csv(데이터_폴더 / "mini.csv", encoding="utf-8", dtype={"학번": str}))


def test_정제하면_100행이_남는다():
    assert len(본) == 100


def test_반은_두_종류만_남는다():
    assert sorted(본["반"].unique()) == ["1반", "2반"]


def test_그룹합이_전체합과_같다():
    assert 본.groupby("반")["점수"].sum().sum() == 본["점수"].sum()


def test_미니_CSV가_손계산_기준과_일치한다():
    평균 = 반별평균(미니)
    assert 평균["1반"] == 80.0
    assert 평균["2반"] == 70.0
    assert len(미니) == 7
