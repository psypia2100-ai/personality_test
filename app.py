import streamlit as st

st.title("❤️😊😂🤣나의 성격 유형은?")
st.caption('간단한 질문을 통해 나의 성향을 알아보세요!')
st.divider()

options =[
    "매우 그렇다",
    "그렇다",
    "보통이다",
    "그렇지 않다",
    "전혀 그렇지 않다"
]
questions=[
    "새로운 사람을 만나는 것이 즐겁다.",
    "현실적인 사실보다 새로운 가능성에 관심이 많다.",
    "결정을 내릴 때 감정보다 논리적인 판단을 중요하게 생각한다.",
    "일을 시작하기 전에 미리 계획을 세우는 편이다."
]

with st.form("personality_test"):
    name = st.text_input("이름")
    st.subheader("성격 유형 검사")

    answers = []
    for i, question in enumerate(questions):
        answer = st.radio(
            f"Q{i+1}.{question}",
            options, index=None, horizontal=True
        )
        answers.append(answer)

    submitted =st.form_submit_button(
        "검사 결과 확인",
        type="primary"
    )

if submitted:
    if not name.strip() or None in answers:
        st.warning("이름과 모든 문항을 입력해주세요.")
    else:
        score = {
            "매우 그렇다":2,
            "그렇다":1,
            "보통이다":0,
            "그렇지 않다":-1,
            "전혀 그렇지 않다":-2
        }

        points=[]
        for answer in answers:
            points.append(score[answer])

        type1 = "E" if points[0] >= 0 else "I"
        type2 = "N" if points[1] >=0 else "S"
        type3 = "T" if points[2] >=0 else "F"
        type4 = "J" if points[3] >=0 else "p"

        result =type1+type2+type3+type4

        st.divider()
        st.header(f"{name}님의 검사결과")
        st.title(result)

    









# coffee =st.radio(
#     "커피 선택",
#     ["아메리카노", "카페라떼", '카프치노']

# )

# size = st.selectbox(
#     "사이즈 선택",
#     ["Tall", "Grande", "venti"]
# )

# st.divider()

# st.write(coffee, size)