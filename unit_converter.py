import streamlit as st

# ─────────────────────────────────────────
# 1. 변환 정보 (카테고리별 단위와 제목)
# ─────────────────────────────────────────
UNITS = {
    "길이": {"title": "길이 변환 : 센티미터<->인치", "units": ["센티미터(cm)", "인치(inch)"]},
    "온도": {"title": "온도 변환 : 화씨<->섭씨", "units": ["화씨", "섭씨"]},
    "무게": {"title": "무게 변환 : 킬로그램<->파운드", "units": ["킬로그램(kg)", "파운드(lbs)"]},
}


# ─────────────────────────────────────────
# 2. 처리(Process): 변환 계산 함수
# ─────────────────────────────────────────
def convert(category, value, from_unit, to_unit):
    # 입력 단위와 출력 단위가 같으면 그대로 반환
    if from_unit == to_unit:
        return value

    if category == "길이":
        # 1 inch = 2.54 cm
        if from_unit == "센티미터(cm)":
            return value / 2.54          # cm → inch
        else:
            return value * 2.54          # inch → cm

    elif category == "온도":
        # 화씨 = (섭씨 * 1.8) + 32
        if from_unit == "섭씨":
            return value * 1.8 + 32      # 섭씨 → 화씨
        else:
            return (value - 32) / 1.8    # 화씨 → 섭씨

    elif category == "무게":
        # 1 kg = 2.20 lbs
        if from_unit == "킬로그램(kg)":
            return value * 2.20          # kg → lbs
        else:
            return value / 2.20          # lbs → kg


# ─────────────────────────────────────────
# 3. 화면 구성(UI)
# ─────────────────────────────────────────
st.set_page_config(page_title="만능 단위 변환기", page_icon="🔄")

# 사이드바: 단위(카테고리) 선택
st.sidebar.header("[단위 선택]")
category = st.sidebar.radio("변환할 단위를 선택하세요", list(UNITS.keys()), index=1)

# 메인 화면
st.title("만능 단위 변환기")

with st.expander("📘 프로그램 설명서 보기 (클릭해 보세요)"):
    st.markdown("""
**프로그램 목적**
길이 · 온도 · 무게 단위를 간편하게 서로 변환합니다.

**사용 방법**
1. 왼쪽 사이드바에서 변환할 단위(길이 / 온도 / 무게)를 선택합니다.
2. 변환할 값을 입력합니다.
3. 입력단위와 출력단위를 고른 뒤 **변환하기** 버튼을 누릅니다.

**변환 종류**
- 길이 : 센티미터(cm) ↔ 인치(inch) (1 inch = 2.54 cm)
- 온도 : 섭씨 ↔ 화씨 (화씨 = 섭씨 × 1.8 + 32)
- 무게 : 킬로그램(kg) ↔ 파운드(lbs) (1 kg = 2.20 lbs)

**사용 기술** : Python, Streamlit

---
📄 설치 방법, 실행 방법, 배포 방법 등 자세한 내용은 **README.md** 파일을 참고하세요.
""")

st.divider()

info = UNITS[category]
units = info["units"]

st.subheader(info["title"])

# 입력(Input): 변환할 숫자
value = st.number_input("변환할 값을 입력하세요", value=100.0, step=1.0)

# 입력 단위 / 출력 단위 선택 (좌우 배치)
col1, col2 = st.columns(2)
with col1:
    from_unit = st.radio("입력단위", units, index=0, key=f"from_{category}")
with col2:
    to_unit = st.radio("출력단위", units, index=1, key=f"to_{category}")

# 변환하기 버튼 → 출력(Output)
if st.button("변환하기"):
    result = convert(category, value, from_unit, to_unit)
    st.success(f"결과 : {value:g} {from_unit} = {result:.2f} {to_unit}")
