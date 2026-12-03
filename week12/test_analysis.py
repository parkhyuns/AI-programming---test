import pandas as pd
from analysis import 정제, 반별평균

# 원본 데이터와 미니 데이터 불러오기
본 = 정제(pd.read_csv("scores_2026.csv"))
미니 = 정제(pd.read_csv("mini.csv"))


# 1. 정제 후 100행이 남는지 검사
def test_정제하면_100행이_남는다():
    assert len(본) == 100


# 2. 반은 1반과 2반만 남는지 검사
def test_반은_두_종류만_남는다():
    assert sorted(본["반"].unique()) == ["1반", "2반"]


# 3. 반별 점수 합계와 전체 점수 합계가 같은지 검사
def test_그룹합이_전체합과_같다():
    assert 본.groupby("반")["점수"].sum().sum() == 본["점수"].sum()


# 4. 미니 데이터의 손계산 평균과 코드 결과가 같은지 검사
def test_손계산과_일치한다():
    assert 반별평균(미니)["1반"] == 80.0