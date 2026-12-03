"""실습용 성적 CSV를 진단하고 정제한 뒤 반별 성적을 비교한다."""

from pathlib import Path

import pandas as pd


데이터_폴더 = Path(__file__).resolve().parent


def 진단(df):
    """정제하기 전의 행·열, 빈칸, 중복, 분류값과 점수 범위를 출력한다."""
    행_수, 열_수 = df.shape
    print(f"전체 행·열: {행_수}행 {열_수}열")
    print(f"열별 빈칸: {df.isna().sum().to_dict()}")
    print(f"완전히 동일한 중복 행: {df.duplicated().sum()}행")
    # 리스트로 출력해 따옴표 안의 앞뒤 공백까지 확인한다.
    print(f"반 종류: {df['반'].unique().tolist()}")
    print(f"과목 종류: {df['과목'].unique().tolist()}")
    print(f"점수 최솟값: {df['점수'].min():g}, 최댓값: {df['점수'].max():g}")


def 정제(df):
    """과제 순서대로 정제하고 단계별 행 수를 출력한다."""
    df = df.copy()
    print(f"시작: {len(df)}행")

    # 점수가 비어 있는 행은 평균을 계산할 수 없어 제외한다.
    df = df.dropna(subset=["점수"])
    print(f"점수 빈칸 제거: {len(df)}행")

    # 다섯 열이 모두 같은 중복은 첫 행만 남긴다.
    df = df.drop_duplicates()
    print(f"중복 제거: {len(df)}행")

    # 반과 과목 값의 앞뒤 공백을 지워 같은 이름으로 묶는다.
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()
    print(f"반·과목 공백 제거: {len(df)}행")

    # 0점과 100점을 포함하는 유효 범위 안의 점수만 남긴다.
    df = df.loc[df["점수"].between(0, 100)]
    print(f"범위 밖 점수 제거: {len(df)}행")
    return df


def 반별평균(df):
    """반 이름을 인덱스로 하는 점수 평균 Series를 반환한다."""
    return df.groupby("반")["점수"].mean()


def main():
    원본 = pd.read_csv(데이터_폴더 / "scores_2026.csv", encoding="utf-8", dtype={"학번": str})
    print("[데이터 진단]")
    진단(원본)

    print("\n[정제]")
    df = 정제(원본)
    print(f"정제된 반: {sorted(df['반'].unique())}")
    print(f"정제된 과목: {sorted(df['과목'].unique())}")

    print("\n[필터링]")
    수학 = df.loc[df["과목"] == "수학"]
    print(f"수학: {len(수학)}행")
    고득점_1반 = df.loc[(df["반"] == "1반") & (df["점수"] >= 90)]
    print(f"1반이면서 90점 이상: {len(고득점_1반)}행")

    print("\n[그룹화]")
    반_평균 = 반별평균(df)
    과목_반_평균 = df.groupby(["과목", "반"])["점수"].mean()
    print("반별 평균")
    print(반_평균.to_string(float_format="{:.2f}".format))
    print("과목과 반별 평균")
    print(과목_반_평균.to_string(float_format="{:.2f}".format))

    print("\n[반별 통계]")
    반별_점수 = df.groupby("반")["점수"]
    통계 = 반별_점수.agg(개수="count", 평균="mean", 중앙값="median", 최댓값="max")
    print(통계.to_string(float_format="{:.2f}".format))

    print("\n[검증]")
    그룹_합계 = 반별_점수.sum().sum()
    전체_합계 = df["점수"].sum()
    그룹_개수 = 반별_점수.count().sum()
    print(f"그룹 점수 합계 {그룹_합계:g} / 전체 점수 합계 {전체_합계:g} "
          f"(일치: {그룹_합계 == 전체_합계})")
    print(f"그룹 개수 합계 {그룹_개수} / 전체 행 수 {len(df)} "
          f"(일치: {그룹_개수 == len(df)})")

    수학_1반_점수 = 수학.loc[수학["반"] == "1반", "점수"]
    print("1반 수학 평균에 사용된 원본 행 (CSV 순서)")
    print(원본.loc[수학_1반_점수.index].to_string(index=False))
    print(f"1반 수학 점수 합계 {수학_1반_점수.sum():g} / {수학_1반_점수.count()}행")
    print(f"1반 수학 원자료 평균 {수학_1반_점수.mean():.2f} / "
          f"그룹 평균 {과목_반_평균.loc[('수학', '1반')]:.2f}")

    print("\n[인코딩]")
    cp949_원본 = pd.read_csv(
        데이터_폴더 / "scores_2026_cp949.csv", encoding="cp949", dtype={"학번": str}
    )
    print(f"CP949 파일을 읽었습니다. UTF-8 파일과 내용 일치: {cp949_원본.equals(원본)}")


if __name__ == "__main__":
    main()
