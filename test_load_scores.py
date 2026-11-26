from pathlib import Path
from load_scores import load_scores

HERE = Path(__file__).parent

def test_빈_줄은_건너뛴다():
    kept, skipped = load_scores(str(HERE / "scores.csv"))
    assert ("윤보람", 64) in kept     # 빈 줄 다음 줄까지 읽었는지
    assert ("서한별", 95) in kept

def test_이름에_쉼표가_있어도_읽는다():
    kept, skipped = load_scores(str(HERE / "scores.csv"))
    assert ("최,네번", 77) in kept

import pytest

def test_없는_파일이면_오류가_난다():
    with pytest.raises(FileNotFoundError):
        load_scores("없는파일.csv")

def test_헤더만_있으면_빈_결과가_나온다():
    kept, skipped = load_scores(str(HERE / "empty.csv"))
    assert kept == []
    assert skipped == []

@pytest.mark.parametrize("점수, 유효", [
    (-1, False),   # 경계 바로 아래
    (0, True),     # ★ 아래쪽 경계 (경계 ①)
    (100, True),   # ★ 위쪽 경계 (경계 ②)
    (101, False),  # 경계 바로 위 (경계 ③)
])
def test_점수_경계값(tmp_path, 점수, 유효):
    f = tmp_path / "임시.csv"
    f.write_text(f"name,score\n홍길동,{점수}\n", encoding="utf-8")
    kept, skipped = load_scores(str(f))
    assert (len(kept) == 1) == 유효

def test_이름이_비어_있으면_건너뛴다():
    kept, skipped = load_scores(str(HERE / "weird.csv"))
    이유들 = [이유 for line_no, 원본, 이유 in skipped]
    assert "이름이 비어 있음" in 이유들   # ,90 줄이 이유와 함께 기록됐다
    assert ("", 90) not in kept           # 빈 이름 줄은 kept에 들어가지 않았다  