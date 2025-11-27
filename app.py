import streamlit as st
from datetime import date

st.set_page_config(page_title="星×五行 属性診断 - ルナ式", page_icon="🔮")

# ===== CSSでフォント＆文字サイズカスタム =====
st.markdown(
    """
    <style>
    /* 全体のベースフォント */
    html, body, [class*="css"]  {
        font-family: "Yu Gothic UI", "Meiryo", system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* 中二病タイトル用 */
    .luna-chuni-title {
        font-family: "Yu Gothic UI", "Meiryo", system-ui, sans-serif;
        font-size: 1.6rem;
        font-weight: 700;
        letter-spacing: 0.15em;
        text-shadow: 0 0 6px rgba(255, 255, 255, 0.6);
        margin-top: 0.5rem;
        margin-bottom: 0.5rem;
    }

    /* 中二病メッセージ用 */
    .luna-chuni-message {
        font-family: "Yu Gothic UI", "Meiryo", system-ui, sans-serif;
        font-size: 1.1rem;
        line-height: 1.9;
        letter-spacing: 0.08em;
        white-space: pre-wrap;
        margin-top: 0.75rem;
    }

    /* ラベル少し大きく */
    label, .stRadio > label {
        font-size: 1.0rem !important;
    }

    /* セクション見出し */
    .luna-section-title {
        font-size: 1.2rem;
        font-weight: 700;
        margin-top: 1rem;
        margin-bottom: 0.3rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🔮 星×五行 属性診断 - ルナ式")

name = st.text_input("名前（ニックネームでもOK）", value="名無しの賢者")

birthday = st.date_input(
    "生年月日を教えてください",
    value=date(1991, 2, 5),
    min_value=date(1900, 1, 1),   # ← 選べる年を広く
    max_value=date(2100, 12, 31), # ← 未来側も余裕を持たせる
)

if st.button("診断する"):

    # ① 太陽星座を判定する関数
    def get_zodiac(month, day):
        if   (month == 3  and day >= 21) or (month == 4 and day <= 19):
            return "牡羊座"
        elif (month == 4  and day >= 20) or (month == 5 and day <= 20):
            return "牡牛座"
        elif (month == 5  and day >= 21) or (month == 6 and day <= 21):
            return "双子座"
        elif (month == 6  and day >= 22) or (month == 7 and day <= 22):
            return "蟹座"
        elif (month == 7  and day >= 23) or (month == 8 and day <= 22):
            return "獅子座"
        elif (month == 8  and day >= 23) or (month == 9 and day <= 22):
            return "乙女座"
        elif (month == 9  and day >= 23) or (month == 10 and day <= 23):
            return "天秤座"
        elif (month == 10 and day >= 24) or (month == 11 and day <= 22):
            return "蠍座"
        elif (month == 11 and day >= 23) or (month == 12 and day <= 21):
            return "射手座"
        elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
            return "山羊座"
        elif (month == 1  and day >= 20) or (month == 2 and day <= 18):
            return "水瓶座"
        else:
            return "魚座"

    zodiac = get_zodiac(birthday.month, birthday.day)

    # ② 星座 → 五行
    zodiac_to_element = {
        "牡羊座": "木",
        "蟹座":   "木",
        "獅子座": "火",
        "射手座": "火",
        "牡牛座": "土",
        "乙女座": "土",
        "山羊座": "土",
        "双子座": "金",
        "天秤座": "金",
        "水瓶座": "金",
        "蠍座":   "水",
        "魚座":   "水",
    }
    element = zodiac_to_element.get(zodiac, "？？")

    # ③ 五行ごとの中二設定
    data = {
        "木": {
            "title": "翠風のシーカー",
            "keywords": "成長 / 再生 / 直感",
            "message": "止まっているようで、君の根は静かに広がっている。\n今日は“新しい一歩”を一つだけ選べ。小さな芽が、やがて世界樹になる。"
        },
        "火": {
            "title": "紅蓮のイグニター",
            "keywords": "情熱 / 突破力 / 戦闘態勢",
            "message": "胸の奥の火種は、まだ本気じゃない。今日は『これだけはやる』と決めて燃やし切れ。焦げるのは迷いか、常識か、それとも――。"
        },
        "土": {
            "title": "黄昏のガーディアン",
            "keywords": "安定 / 防御 / 現実化",
            "message": "君は“守る力”に祝福された存在だ。今日は足元を固める一手を選べ。地盤が固まるほど、運命は君を信頼する。"
        },
        "金": {
            "title": "白金のストラテジスト",
            "keywords": "知性 / 言葉 / 分析",
            "message": "世界は感情で動き、君は思考で切り拓く。今日は『じっくり考える時間』を15分だけ確保せよ。一つの仮説が、物語のルートを書き換える。"
        },
        "水": {
            "title": "深淵のドリフター",
            "keywords": "感情 / 霊感 / 共感",
            "message": "揺らぐ心は、弱さではなく“センサー”だ。今日は心が動いた瞬間をメモしろ。その一行が、未来の君へのメッセージになる。"
        },
    }

    info = data.get(element, None)

    # ===== 表示部分 =====
    st.markdown('<div class="luna-section-title">🌟 星×五行プロフィール</div>', unsafe_allow_html=True)
    st.write(f"**名前：{name}**")
    st.write(f"**太陽星座：{zodiac}**")
    st.write(f"**五行属性：{element}**")

    # 画像表示（use_container_width推奨）
    img_path_map = {
        "木": "img/moku.png",
        "火": "img/hi.png",
        "土": "img/tsuchi.png",
        "金": "img/kin.png",
        "水": "img/mizu.png",
    }
    img_path = img_path_map.get(element)
    if img_path:
        st.image(img_path, use_container_width=True)

    if info:
        # 中二病タイトル
        st.markdown(
            f'<div class="luna-chuni-title">🕯 二つ名：{info["title"]}</div>',
            unsafe_allow_html=True,
        )
        # キーワード
        st.write(f"キーワード：{info['keywords']}")
        # 中二病メッセージ本体
        st.markdown(
            f'<div class="luna-chuni-message">{info["message"]}</div>',
            unsafe_allow_html=True,
        )
    else:
        st.write("属性計算中にエラーが起きたみたい。もう一度試してみてね。")
