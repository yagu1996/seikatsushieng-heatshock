import streamlit as st
from datetime import datetime

# ==========================================
# ページ設定・強制ライトモードCSS
# ==========================================
st.set_page_config(
    page_title="生活支援技術：ヒートショック予防 ワークシート",
    page_icon="🛁",
    layout="centered"
)

st.markdown("""
<style>
/* 強制ライトモード（スマホのダークモード対策） */
html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
    background-color: #FFFFFF !important;
    color: #111111 !important;
}
.stMarkdown, .stText, p, li, label, span, div {
    color: #111111 !important;
}
h1, h2, h3 {
    color: #1B365D !important;
    border-bottom: 2px solid #E0E7EF;
    padding-bottom: 4px;
}
ruby {
    ruby-align: center;
}
rt {
    font-size: 0.65em;
    color: #333333 !important;
}
/* 入力欄の視認性確保 */
textarea, input[type="text"], .stSelectbox div[data-baseweb="select"] {
    background-color: #F8FAFC !important;
    color: #111111 !important;
    border: 1px solid #94A3B8 !important;
}
/* ボタンのコントラスト確保 */
.stButton > button, .stDownloadButton > button {
    background-color: #1B365D !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
    font-weight: bold !important;
    border: none !important;
    padding: 0.5rem 1rem !important;
}
.stButton > button *, .stDownloadButton > button * {
    color: #FFFFFF !important;
}
.case-box {
    background-color: #FEF9E7;
    border-left: 5px solid #D68910;
    padding: 14px;
    border-radius: 6px;
    margin-bottom: 16px;
    line-height: 2.1;
}
.info-box {
    background-color: #EBF5FB;
    border-left: 5px solid #2E86C1;
    padding: 12px;
    border-radius: 6px;
    margin-bottom: 14px;
    line-height: 2.0;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# リセット用コールバック（エラー防止）
# ==========================================
WIDGET_KEYS = [
    "class_name", "student_id", "nickname", "group_name",
    "pair_memo", "case_risks", "case_env", "case_voice",
    "q1", "q2", "q3", "reflection_learned", "reflection_question"
]

def reset_all():
    for k in WIDGET_KEYS:
        if k in st.session_state:
            del st.session_state[k]

# ==========================================
# タイトル
# ==========================================
st.markdown("""
<h1><ruby>生活支援技術<rt>せいかつしえんぎじゅつ</rt></ruby>：<ruby>清潔保持<rt>せいけつほじ</rt></ruby>とヒートショック<ruby>予防<rt>よぼう</rt></ruby></h1>
<p><ruby>配布用<rt>はいふよう</rt></ruby>ワークシート<ruby>兼<rt>けん</rt></ruby><ruby>振<rt>ふ</rt></ruby>り<ruby>返<rt>かえ</rt></ruby>りシート（スマホ<ruby>入力用<rt>にゅうりょくよう</rt></ruby>）</p>
""", unsafe_allow_html=True)

# ==========================================
# 学生情報（必須）
# ==========================================
st.markdown("<h2><ruby>基本情報<rt>きほんじょうほう</rt></ruby>（<ruby>必須<rt>ひっす</rt></ruby>）</h2>", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    class_name = st.selectbox(
        "クラス（必須（ひっす））",
        ["選択（せんたく）してください", "26A", "26B", "27A", "27B"],
        key="class_name"
    )
    student_id = st.text_input(
        "学籍番号（がくせきばんごう）（例（れい）：926xxxx）",
        placeholder="926xxxx",
        key="student_id"
    )
with col2:
    group_name = st.selectbox(
        "グループ",
        ["個人（こじん）ワーク", "1班（はん）", "2班（はん）", "3班（はん）", "4班（はん）", "5班（はん）", "6班（はん）"],
        key="group_name"
    )
    nickname = st.text_input(
        "氏名（しめい）またはニックネーム",
        placeholder="例（れい）：タロウ",
        key="nickname"
    )

# ==========================================
# Part 1: 導入ペアワーク
# ==========================================
st.markdown("<h2>Part 1：<ruby>導入<rt>どうにゅう</rt></ruby>ペアワーク</h2>", unsafe_allow_html=True)
st.markdown("""
<div class="info-box">
なぜ<ruby>冬<rt>ふゆ</rt></ruby>のお<ruby>風呂<rt>ふろ</rt></ruby>で<ruby>亡<rt>な</rt></ruby>くなる<ruby>人<rt>ひと</rt></ruby>が<ruby>多<rt>おお</rt></ruby>いのでしょうか？ペアで<ruby>話<rt>はな</rt></ruby>し<ruby>合<rt>あ</rt></ruby>った<ruby>内容<rt>ないよう</rt></ruby>をメモしましょう。
</div>
""", unsafe_allow_html=True)

pair_memo = st.text_area(
    "ペアワークのメモ（任意（にんい））",
    height=90,
    placeholder="例（れい）：脱衣所（だついじょ）が寒（さむ）いから、お湯（ゆ）が熱（あつ）すぎるから など",
    key="pair_memo"
)

# ==========================================
# Part 2: ケーススタディ
# ==========================================
st.markdown("<h2>Part 2：ケーススタディ（<ruby>事例検討<rt>じれいけんとう</rt></ruby>）</h2>", unsafe_allow_html=True)
st.markdown("""
<div class="case-box">
<strong>【<ruby>事例<rt>じれい</rt></ruby>】Aさん（82<ruby>歳<rt>さい</rt></ruby>・<ruby>女性<rt>じょせい</rt></ruby>・<ruby>要介護<rt>ようかいご</rt></ruby>1・<ruby>独居<rt>どっきょ</rt></ruby>）</strong><br>
・<ruby>持病<rt>じびょう</rt></ruby>：<ruby>高血圧<rt>こうけつあつ</rt></ruby>があり、<ruby>降圧剤<rt>こうあつざい</rt></ruby>を<ruby>服用中<rt>ふくようちゅう</rt></ruby>。<br>
・<ruby>住環境<rt>じゅうかんきょう</rt></ruby>：<ruby>築<rt>ちく</rt></ruby>40<ruby>年<rt>ねん</rt></ruby>の<ruby>木造一戸建<rt>もくぞういっこだ</rt></ruby>て。<ruby>脱衣所<rt>だついじょ</rt></ruby>に<ruby>暖房器具<rt>だんぼうきぐ</rt></ruby>はなく、<ruby>冬場<rt>ふゆば</rt></ruby>はとても<ruby>寒<rt>さむ</rt></ruby>い。<br>
・<ruby>生活習慣<rt>せいかつしゅうかん</rt></ruby>：「お<ruby>風呂<rt>ふろ</rt></ruby>は43℃くらいの<ruby>熱<rt>あつ</rt></ruby>いお<ruby>湯<rt>ゆ</rt></ruby>に<ruby>肩<rt>かた</rt></ruby>までしっかり<ruby>浸<rt>つ</rt></ruby>からないと<ruby>入<rt>はい</rt></ruby>った<ruby>気<rt>き</rt></ruby>がしない」と<ruby>話<rt>はな</rt></ruby>す。<ruby>夕食後<rt>ゆうしょくご</rt></ruby>すぐにお<ruby>風呂<rt>ふろ</rt></ruby>に<ruby>入<rt>はい</rt></ruby>るのが<ruby>日課<rt>にっか</rt></ruby>。
</div>
""", unsafe_allow_html=True)

case_risks = st.text_area(
    "① Aさんのヒートショックのリスク要因（よういん）を挙（あ）げよう",
    height=100,
    placeholder="例（れい）：脱衣所（だついじょ）が寒（さむ）い、43℃の高温浴（こうおんよく）、食後（しょくご）すぐの入浴（にゅうよく） など",
    key="case_risks"
)

case_env = st.text_area(
    "② 環境整備（かんきょうせいび）や入浴手順（にゅうよくてじゅん）の工夫（くふう）を考（かんが）えよう",
    height=100,
    placeholder="例（れい）：シャワーの蒸気（じょうき）で浴室（よくしつ）を温（あたた）める、入浴時間（にゅうよくじかん）を食後（しょくご）1時間後（じかんご）にする など",
    key="case_env"
)

case_voice = st.text_area(
    "③ Aさんの気持（きも）ちを尊重（そんちょう）した「声（こえ）かけ」を考（かんが）えよう",
    height=100,
    placeholder="例（れい）：「最初（さいしょ）は40℃で体（からだ）を慣（な）らしてから、少（すこ）しずつ温（あたた）めましょうか」など",
    key="case_voice"
)

# ==========================================
# Part 3: 確認ミニテスト
# ==========================================
st.markdown("<h2>Part 3：<ruby>確認<rt>かくにん</rt></ruby>ミニテスト（3<ruby>問<rt>もん</rt></ruby>）</h2>", unsafe_allow_html=True)

q1 = st.radio(
    "問（とい）1：寒（さむ）い脱衣所（だついじょ）に入（はい）ったとき、血管（けっかん）と血圧（けつあつ）はどうなりますか？",
    [
        "選択（せんたく）してください",
        "1. 血管（けっかん）が収縮（しゅうしゅく）し、血圧（けつあつ）が急上昇（きゅうじょうしょう）する",
        "2. 血管（けっかん）が拡張（かくちょう）し、血圧（けつあつ）が急降下（きゅうこうか）する",
        "3. 血管（けっかん）も血圧（けつあつ）も変化（へんか）しない"
    ],
    key="q1"
)

q2 = st.radio(
    "問（とい）2：ヒートショックを防（ふせ）ぐための安全（あんぜん）なお湯（ゆ）の温度（おんど）と入浴時間（にゅうよくじかん）の目安（めやす）は？",
    [
        "選択（せんたく）してください",
        "1. 42〜44℃で20分以上（ぷんいじょう）",
        "2. 38〜40℃で10分以内（ふんいない）",
        "3. 35℃以下（いか）で30分以上（ぷんいじょう）"
    ],
    key="q2"
)

q3 = st.radio(
    "問（とい）3：入浴（にゅうよく）を避（さ）けるべきタイミングとして適切（てきせつ）なものはどれですか？",
    [
        "選択（せんたく）してください",
        "1. 夕食（ゆうしょく）の1時間前（じかんまえ）",
        "2. 水分補給（すいぶんほきゅう）をしたあと",
        "3. 食後（しょくご）すぐ・飲酒後（いんしゅご）"
    ],
    key="q3"
)

if st.button("ミニテストを採点（さいてん）する"):
    score = 0
    if q1.startswith("1."):
        score += 1
        st.success("問（とい）1：正解（せいかい）！ 寒（さむ）さで血管（けっかん）が縮（ちぢ）み、血圧（けつあつ）が急上昇（きゅうじょうしょう）します。")
    else:
        st.error("問（とい）1：不正解（ふせいかい）。正解（せいかい）は「1」です。")

    if q2.startswith("2."):
        score += 1
        st.success("問（とい）2：正解（せいかい）！ 38〜40℃（41℃以下（いか））、10分以内（ふんいない）が目安（めやす）です。")
    else:
        st.error("問（とい）2：不正解（ふせいかい）。正解（せいかい）は「2」です。")

    if q3.startswith("3."):
        score += 1
        st.success("問（とい）3：正解（せいかい）！ 食後（しょくご）すぐや飲酒後（いんしゅご）は血圧（けつあつ）が下（さ）がりやすく危険（きけん）です。")
    else:
        st.error("問（とい）3：不正解（ふせいかい）。正解（せいかい）は「3」です。")

    st.info(f"あなたの得点（とくてん）： {score} / 3 点（てん）")

# ==========================================
# Part 4: 振り返りシート
# ==========================================
st.markdown("<h2>Part 4：<ruby>振<rt>ふ</rt></ruby>り<ruby>返<rt>かえ</rt></ruby>りシート</h2>", unsafe_allow_html=True)

reflection_learned = st.text_area(
    "今日（きょう）の授業（じゅぎょう）で学（まな）んだこと・実習（じっしゅう）や現場（げんば）で活（い）かしたいこと（必須（ひっす））",
    height=110,
    key="reflection_learned"
)

reflection_question = st.text_area(
    "疑問点（ぎもんてん）・質問（しつもん）（任意（にんい））",
    height=80,
    key="reflection_question"
)

# ==========================================
# 提出用テキスト作成・ダウンロード
# ==========================================
st.markdown("<h2><ruby>提出<rt>ていしゅつ</rt></ruby>（Google Classroomなど）</h2>", unsafe_allow_html=True)

missing = []
if class_name == "選択（せんたく）してください":
    missing.append("クラス")
if not student_id.strip():
    missing.append("学籍番号（がくせきばんごう）")
if not nickname.strip():
    missing.append("氏名（しめい）またはニックネーム")
if not reflection_learned.strip():
    missing.append("振（ふ）り返（かえ）り（学（まな）んだこと）")

if missing:
    st.warning("未入力（みにゅうりょく）の必須項目（ひっすこうもく）があります： " + "、".join(missing))
else:
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    submission_text = f"""【生活支援技術：ヒートショック予防 ワークシート】
提出日時：{now_str}
クラス：{class_name}
学籍番号：{student_id}
氏名：{nickname}
グループ：{group_name}

■ Part 1：導入ペアワーク
{pair_memo if pair_memo.strip() else "（未記入）"}

■ Part 2：ケーススタディ（Aさん）
① リスク要因：
{case_risks if case_risks.strip() else "（未記入）"}

② 環境整備・手順の工夫：
{case_env if case_env.strip() else "（未記入）"}

③ 声かけ：
{case_voice if case_voice.strip() else "（未記入）"}

■ Part 3：確認ミニテスト
問1：{q1}
問2：{q2}
問3：{q3}

■ Part 4：振り返り
学んだこと：
{reflection_learned}

疑問点・質問：
{reflection_question if reflection_question.strip() else "（なし）"}
"""
    st.markdown("<p><ruby>以下<rt>いか</rt></ruby>の<ruby>提出用<rt>ていしゅつよう</rt></ruby>テキストをコピーするか、TXTファイルで<ruby>保存<rt>ほぞん</rt></ruby>して<ruby>提出<rt>ていしゅつ</rt></ruby>してください。</p>", unsafe_allow_html=True)
    st.code(submission_text, language=None)
    st.download_button(
        label="提出用（ていしゅつよう）TXTファイルをダウンロード",
        data=submission_text.encode("utf-8"),
        file_name=f"heatshock_{class_name}_{student_id}.txt",
        mime="text/plain"
    )

st.markdown("---")
st.button("入力（にゅうりょく）をすべてリセットする", on_click=reset_all)
