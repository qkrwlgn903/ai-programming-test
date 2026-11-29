import pandas as pd
df = pd.read_csv("scores_2026.csv")



def 정제(df):
    정제본 = df.copy()
    print(f"시작 {len(정제본)}")

    # 점수가 비어 있는 행을 삭제한다.
    정제본 = 정제본.dropna(subset=["점수"])
    정제본["점수"] = 정제본["점수"].astype(int)
    print(f"빈 칸 제거 {len(정제본)}")

    # 모든 열이 같은 중복 행을 하나만 남긴다.
    정제본 = 정제본.drop_duplicates()
    print(f"중복 제거 {len(정제본)}")

    # 반과 과목의 앞뒤 공백을 제거한다.
    #정제본["반"] = 정제본["반"].str.strip()
    #정제본["과목"] = 정제본["과목"].str.strip()
    print(f"공백 제거 {len(정제본)}")

    # 점수가 0~100 범위를 벗어난 행을 삭제한다.
    정제본 = 정제본[정제본["점수"].between(0, 100)]
    print(f"범위 밖 제거 {len(정제본)}")

    return 정제본

print(정제(df))



df = df[df["과목"] == "수학"]
print(len(df))




정제본 = 정제(df)

# 반별 점수 평균
반별_평균 = 정제본.groupby("반")["점수"].mean()
print(반별_평균)

# 과목과 반별 점수 평균
과목_반별_평균 = 정제본.groupby(["과목", "반"])["점수"].mean()
print(과목_반별_평균)


def 반별평균(df):
    반별_통계 = df.groupby("반")["점수"].agg(
        개수="count",
        평균="mean",
        중앙값="median",
        최댓값="max",
    ).round(2)
    print(반별_통계)
    return 반별_통계["평균"]


반별평균(정제본)

print("----------------------------------------")

# ② 합계 일치 — 묶어도 총합은 변하지 않아야 합니다
df.groupby("반")["점수"].sum().sum() # 7484.0
df["점수"].sum() # 7484.0 ← 같아야 합니다
df.groupby("반")["점수"].count().sum() # 100
len(df) # 100 ← 같아야 합니다
# ④ 스팟 체크 — 결과 표에서 한 칸을 골라 원본에서 직접 셉니다
df[(df["반"]=="1반") & (df["과목"]=="수학")]["점수"]

print(df[(df["반"]=="1반") & (df["과목"]=="수학")]["점수"])
print(df.groupby("반")["점수"].sum().sum())
print(df["점수"].sum())
print(df.groupby("반")["점수"].count().sum())
print(len(df))