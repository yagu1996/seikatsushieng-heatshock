import json
import os
import re
from datetime import datetime
import streamlit as st
import streamlit.components.v1 as components

# ==========================================
# 設定（必要に応じて特定の授業URLに変更可能）
# ==========================================
CLASSROOM_URL = "https://classroom.google.com/"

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
/* ==========================================
   完全強制ライトモード（スマホのダークモード対策）
   ========================================== */
:root, html, body {
    color-scheme: light !important;
    background-color: #FFFFFF !important;
    color: #111111 !important;
}
[data-testid="stAppViewContainer"],
[data-testid="stHeader"],
[data-testid="stMain"],
.main,
.block-container {
    background-color: #FFFFFF !important;
    color: #111111 !important;
}
.stMarkdown, .stText, p, li, label, span {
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

/* テキスト入力欄・テキストエリア */
textarea,
input[type="text"] {
    background-color: #FFFFFF !important;
    color: #111111 !important;
    -webkit-text-fill-color: #111111 !important;
    border: 1.5px solid #64748B !important;
}
textarea::placeholder,
input[type="text"]::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}

/* セレクトボックス本体 */
div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #111111 !important;
    border: 1.5px solid #64748B !important;
}
div[data-baseweb="select"] span,
div[data-baseweb="select"] div,
div[data-baseweb="select"] input {
    color: #111111 !important;
    -webkit-text-fill-color: #111111 !important;
}
div[data-baseweb="select"] svg {
    fill: #111111 !important;
    color: #111111 !important;
}

/* セレクトボックスを開いたときの選択肢メニュー（ダークモードで黒背景になるのを防止） */
div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
div[data-baseweb="menu"],
ul[role="listbox"] {
    background-color: #FFFFFF !important;
    color: #111111 !important;
    border: 1px solid #94A3B8 !important;
}
li[role="option"],
li[role="option"] * {
    background-color: #FFFFFF !important;
    color: #111111 !important;
    -webkit-text-fill-color: #111111 !important;
}
li[role="option"]:hover,
li[role="option"][aria-selected="true"],
li[role="option"][aria-selected="true"] * {
    background-color: #DBEAFE !important;
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
    font-weight: bold !important;
}

/* ラジオボタン（ミニテストの選択肢）の視認性強化 */
div[role="radiogroup"] {
    gap: 8px;
}
div[role="radiogroup"] > label {
    background-color: #F8FAFC !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
    padding: 10px 12px !important;
    margin-bottom: 4px !important;
}
div[role="radiogroup"] label p,
div[role="radiogroup"] label span,
div[role="radiogroup"] label div {
    color: #111111 !important;
    -webkit-text-fill-color: #111111 !important;
    font-size: 1rem !important;
}

/* 折りたたみ（Expander）・コード表示枠 */
[data-testid="stExpander"],
[data-testid="stExpander"] details,
[data-testid="stExpander"] summary {
    background-color: #F8FAFC !important;
    color: #111111 !important;
    border-color: #CBD5E1 !important;
}
pre, code, [data-testid="stCodeBlock"] {
    background-color: #F1F5F9 !important;
    color: #111111 !important;
}

/* ボタンのコントラスト確保 */
.stButton > button, .stDownloadButton > button {
    background-color: #1B365D !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border-radius: 8px !important;
    font-weight: bold !important;
    border: none !important;
    padding: 0.55rem 1.1rem !important;
}
.stButton > button *, .stDownloadButton > button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}


/* アラート枠（st.warning / st.error / st.success / st.info）の視認性確保 */
[data-testid="stAlert"],
[data-testid="stNotification"] {
    background-color: #F8FAFC !important;
    border: 1.5px solid #94A3B8 !important;
    border-radius: 8px !important;
}
[data-testid="stAlert"] *,
[data-testid="stNotification"] * {
    color: #111111 !important;
    -webkit-text-fill-color: #111111 !important;
}
/* 警告メッセージ用カスタムボックス（白背景＋濃い文字で確実に読める配色） */
.warn-box {
    background-color: #FEF3C7 !important;
    border: 1.5px solid #D97706 !important;
    border-left: 6px solid #B45309 !important;
    color: #78350F !important;
    padding: 12px 14px;
    border-radius: 8px;
    font-weight: bold;
    margin: 10px 0 14px 0;
    line-height: 2.1;
}
.warn-box *, .warn-box ruby, .warn-box rt {
    color: #78350F !important;
    -webkit-text-fill-color: #78350F !important;
}

/* Google Classroom起動ボタン */
.classroom-btn-wrap {
    margin: 12px 0 16px 0;
}
a.classroom-btn {
    display: block;
    width: 100%;
    box-sizing: border-box;
    text-align: center;
    background-color: #1A73E8 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    text-decoration: none !important;
    border-radius: 10px;
    padding: 14px 16px;
    font-size: 16px;
    font-weight: bold;
    box-shadow: 0 2px 6px rgba(0,0,0,0.15);
    line-height: 1.9;
}
a.classroom-btn:hover {
    background-color: #1557B0 !important;
    color: #FFFFFF !important;
}
a.classroom-btn ruby, a.classroom-btn rt {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}
a.classroom-btn rt {
    font-size: 0.62em;
    color: #E8F0FE !important;
    -webkit-text-fill-color: #E8F0FE !important;
}
.case-box {
    background-color: #FEF9E7;
    border-left: 5px solid #D68910;
    padding: 14px;
    border-radius: 6px;
    margin-bottom: 16px;
    line-height: 2.2;
}
.info-box {
    background-color: #EBF5FB;
    border-left: 5px solid #2E86C1;
    padding: 12px;
    border-radius: 6px;
    margin-bottom: 14px;
    line-height: 2.1;
}
.save-badge {
    background-color: #ECFDF5;
    border: 1px solid #10B981;
    color: #065F46 !important;
    padding: 8px 12px;
    border-radius: 6px;
    font-size: 0.9rem;
    margin-bottom: 12px;
    line-height: 1.9;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 自動保存・復元用ヘルパー関数
# ==========================================
DRAFTS_DIR = "saved_drafts"
os.makedirs(DRAFTS_DIR, exist_ok=True)

CLASS_OPTIONS = ["選択（せんたく）してください", "26A", "26B", "27A", "27B"]
GROUP_OPTIONS = [
    "個人（こじん）ワーク",
    "1班（はん）", "2班（はん）", "3班（はん）",
    "4班（はん）", "5班（はん）", "6班（はん）"
]
Q1_OPTIONS = [
    "選択（せんたく）してください",
    "1. 血管（けっかん）が収縮（しゅうしゅく）し、血圧（けつあつ）が急上昇（きゅうじょうしょう）する",
    "2. 血管（けっかん）が拡張（かくちょう）し、血圧（けつあつ）が急降下（きゅうこうか）する",
    "3. 血管（けっかん）も血圧（けつあつ）も変化（へんか）しない"
]
Q2_OPTIONS = [
    "選択（せんたく）してください",
    "1. 42〜44℃で20分以上（ぷんいじょう）",
    "2. 38〜40℃で10分以内（ぷんいない）",
    "3. 35℃以下（いか）で30分以上（ぷんいじょう）"
]
Q3_OPTIONS = [
    "選択（せんたく）してください",
    "1. 夕食（ゆうしょく）の1時間前（じかんまえ）",
    "2. 水分補給（すいぶんほきゅう）をしたあと",
    "3. 食後（しょくご）すぐ・飲酒後（いんしゅご）"
]

SAVED_FIELD_KEYS = [
    "group_name", "nickname", "pair_memo",
    "case_risks", "case_env", "case_voice",
    "q1", "q2", "q3",
    "reflection_learned", "reflection_question"
]
ALL_WIDGET_KEYS = ["class_name", "student_id"] + SAVED_FIELD_KEYS


def make_user_key(cls_name: str, stu_id: str) -> str:
    clean_id = re.sub(r"[^0-9A-Za-z_-]", "", stu_id.strip())
    if cls_name == CLASS_OPTIONS[0] or not clean_id:
        return ""
    return f"{cls_name}_{clean_id}"


def draft_path(user_key: str) -> str:
    return os.path.join(DRAFTS_DIR, f"{user_key}.json")


def load_draft(user_key: str) -> dict:
    path = draft_path(user_key)
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}
    return {}


def save_draft(user_key: str, data: dict) -> None:
    path = draft_path(user_key)
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


def reset_all():
    cls_val = st.session_state.get("class_name", CLASS_OPTIONS[0])
    id_val = st.session_state.get("student_id", "")
    u_key = make_user_key(cls_val, id_val)
    if u_key:
        p = draft_path(u_key)
        if os.path.exists(p):
            try:
                os.remove(p)
            except Exception:
                pass
    for k in ALL_WIDGET_KEYS + ["loaded_user_key", "restored_notice"]:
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
# 基本情報（クラス・学籍番号をキーに自動保存・復元）
# ==========================================
st.markdown("<h2><ruby>基本情報<rt>きほんじょうほう</rt></ruby>（<ruby>必須<rt>ひっす</rt></ruby>）</h2>", unsafe_allow_html=True)
st.markdown("""
<div class="info-box">
<strong>【<ruby>自動保存<rt>じどうほぞん</rt></ruby>について】</strong><br>
クラスと<ruby>学籍番号<rt>がくせきばんごう</rt></ruby>を<ruby>入力<rt>にゅうりょく</rt></ruby>すると、<ruby>入力内容<rt>にゅうりょくないよう</rt></ruby>が<ruby>自動<rt>じどう</rt></ruby>で<ruby>保存<rt>ほぞん</rt></ruby>されます。<ruby>途中<rt>とちゅう</rt></ruby>でブラウザを<ruby>閉<rt>と</rt></ruby>じても、<ruby>同<rt>おな</rt></ruby>じクラスと<ruby>学籍番号<rt>がくせきばんごう</rt></ruby>を<ruby>入<rt>い</rt></ruby>れれば<ruby>復元<rt>ふくげん</rt></ruby>されます。
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    class_name = st.selectbox(
        "クラス（必須（ひっす））",
        CLASS_OPTIONS,
        key="class_name"
    )
with col2:
    student_id = st.text_input(
        "学籍番号（がくせきばんごう）（例（れい）：926xxxx）",
        placeholder="926xxxx",
        key="student_id"
    )

# クラス＋学籍番号が入力された時点で、後続ウィジェット生成前に下書きを復元
user_key = make_user_key(class_name, student_id)
if user_key and st.session_state.get("loaded_user_key") != user_key:
    saved = load_draft(user_key)
    if saved:
        for field in SAVED_FIELD_KEYS:
            if field in saved:
                st.session_state[field] = saved[field]
        st.session_state["restored_notice"] = saved.get("_saved_at", "")
    else:
        st.session_state["restored_notice"] = ""
    st.session_state["loaded_user_key"] = user_key

if st.session_state.get("restored_notice"):
    st.markdown(
        f'<div class="save-badge">✅ <ruby>前回<rt>ぜんかい</rt></ruby>の<ruby>入力内容<rt>にゅうりょくないよう</rt></ruby>を<ruby>復元<rt>ふくげん</rt></ruby>しました（<ruby>保存時刻<rt>ほぞんじこく</rt></ruby>：{st.session_state["restored_notice"]}）</div>',
        unsafe_allow_html=True
    )

col3, col4 = st.columns(2)
with col3:
    group_name = st.selectbox(
        "グループ",
        GROUP_OPTIONS,
        key="group_name"
    )
with col4:
    nickname = st.text_input(
        "氏名（しめい）またはニックネーム（必須（ひっす））",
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
    Q1_OPTIONS,
    key="q1"
)

q2 = st.radio(
    "問（とい）2：ヒートショックを防（ふせ）ぐための安全（あんぜん）なお湯（ゆ）の温度（おんど）と入浴時間（にゅうよくじかん）の目安（めやす）は？",
    Q2_OPTIONS,
    key="q2"
)

q3 = st.radio(
    "問（とい）3：入浴（にゅうよく）を避（さ）けるべきタイミングとして適切（てきせつ）なものはどれですか？",
    Q3_OPTIONS,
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
        st.success("問（とい）2：正解（せいかい）！ 38〜40℃（41℃以下（いか））、10分以内（ぷんいない）が目安（めやす）です。")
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
# 自動保存の実行
# ==========================================
if user_key:
    current_data = {field: st.session_state.get(field, "") for field in SAVED_FIELD_KEYS}
    current_data["_saved_at"] = datetime.now().strftime("%H:%M:%S")
    save_draft(user_key, current_data)

# ==========================================
# 提出用テキスト作成・専用コピーボタン・ダウンロード・Classroom起動
# ==========================================
st.markdown("<h2><ruby>提出<rt>ていしゅつ</rt></ruby>（Google Classroom）</h2>", unsafe_allow_html=True)

missing = []
if class_name == CLASS_OPTIONS[0]:
    missing.append("クラス")
if not student_id.strip():
    missing.append("学籍番号（がくせきばんごう）")
if not nickname.strip():
    missing.append("氏名（しめい）またはニックネーム")
if not reflection_learned.strip():
    missing.append("振（ふ）り返（かえ）り（学（まな）んだこと）")

if missing:
    missing_html = "、".join(missing)
    st.markdown(
        f'<div class="warn-box">⚠️ <ruby>未入力<rt>みにゅうりょく</rt></ruby>の<ruby>必須項目<rt>ひっすこうもく</rt></ruby>があります：{missing_html}</div>',
        unsafe_allow_html=True
    )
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

    st.markdown(
        "<p>① <ruby>下<rt>した</rt></ruby>の<ruby>緑色<rt>みどりいろ</rt></ruby>のボタンを<ruby>押<rt>お</rt></ruby>してテキストをコピーするか、TXTファイルを<ruby>保存<rt>ほぞん</rt></ruby>してください。</p>",
        unsafe_allow_html=True
    )

    # 方法①：ルビ付き日本語の専用コピーボタン（HTML + JavaScript）
    escaped_text = json.dumps(submission_text)
    copy_button_html = f"""
    <!DOCTYPE html>
    <html lang="ja">
    <head>
    <meta charset="UTF-8">
    <style>
      body {{
        margin: 0;
        padding: 4px 0;
        background-color: #FFFFFF;
        font-family: -apple-system, BlinkMacSystemFont, "Hiragino Sans", "Noto Sans JP", sans-serif;
      }}
      #copyBtn {{
        width: 100%;
        background-color: #0F766E;
        color: #FFFFFF;
        border: none;
        border-radius: 10px;
        padding: 14px 16px;
        font-size: 16px;
        font-weight: bold;
        cursor: pointer;
        box-shadow: 0 2px 6px rgba(0,0,0,0.15);
        line-height: 1.9;
        transition: background-color 0.2s ease;
      }}
      #copyBtn:hover {{
        background-color: #115E59;
      }}
      #copyBtn.copied {{
        background-color: #15803D;
      }}
      ruby {{
        ruby-align: center;
      }}
      rt {{
        font-size: 0.62em;
        color: #E6FFFA;
      }}
      #statusMsg {{
        margin-top: 8px;
        font-size: 14px;
        font-weight: bold;
        text-align: center;
        min-height: 24px;
        line-height: 1.8;
      }}
    </style>
    </head>
    <body>
      <button id="copyBtn" onclick="copySubmissionText()">
        <ruby>提出用<rt>ていしゅつよう</rt></ruby>テキストをコピーする（<ruby>貼<rt>は</rt></ruby>り<ruby>付<rt>つ</rt></ruby>け<ruby>提出用<rt>ていしゅつよう</rt></ruby>）
      </button>
      <div id="statusMsg"></div>

      <script>
        const textToCopy = {escaped_text};

        function showSuccess() {{
          const btn = document.getElementById("copyBtn");
          const msg = document.getElementById("statusMsg");
          btn.classList.add("copied");
          btn.innerHTML = "✅ コピーしました！（<ruby>貼<rt>は</rt></ruby>り<ruby>付<rt>つ</rt></ruby>けできます）";
          msg.style.color = "#15803D";
          msg.innerHTML = "<ruby>下<rt>した</rt></ruby>のボタンからGoogle Classroomを<ruby>開<rt>ひら</rt></ruby>いて<ruby>貼<rt>は</rt></ruby>り<ruby>付<rt>つ</rt></ruby>けて<ruby>提出<rt>ていしゅつ</rt></ruby>してください。";
          setTimeout(() => {{
            btn.classList.remove("copied");
            btn.innerHTML = '<ruby>提出用<rt>ていしゅつよう</rt></ruby>テキストをコピーする（<ruby>貼<rt>は</rt></ruby>り<ruby>付<rt>つ</rt></ruby>け<ruby>提出用<rt>ていしゅつよう</rt></ruby>）';
          }}, 3500);
        }}

        function fallbackCopy() {{
          const ta = document.createElement("textarea");
          ta.value = textToCopy;
          ta.style.position = "fixed";
          ta.style.left = "-9999px";
          document.body.appendChild(ta);
          ta.focus();
          ta.select();
          try {{
            const ok = document.execCommand("copy");
            document.body.removeChild(ta);
            if (ok) {{
              showSuccess();
              return;
            }}
          }} catch (e) {{
            document.body.removeChild(ta);
          }}
          const msg = document.getElementById("statusMsg");
          msg.style.color = "#B91C1C";
          msg.innerHTML = "<ruby>自動<rt>じどう</rt></ruby>コピーできませんでした。<ruby>下<rt>した</rt></ruby>の<ruby>枠<rt>わく</rt></ruby>から<ruby>手動<rt>しゅどう</rt></ruby>でコピーしてください。";
        }}

        function copySubmissionText() {{
          if (navigator.clipboard && navigator.clipboard.writeText) {{
            navigator.clipboard.writeText(textToCopy).then(showSuccess).catch(fallbackCopy);
          }} else {{
            fallbackCopy();
          }}
        }}
      </script>
    </body>
    </html>
    """
    components.html(copy_button_html, height=115)

    st.download_button(
        label="提出用（ていしゅつよう）TXTファイルをダウンロード",
        data=submission_text.encode("utf-8"),
        file_name=f"heatshock_{class_name}_{student_id}.txt",
        mime="text/plain"
    )

    with st.expander("提出用（ていしゅつよう）テキストを確認（かくにん）・手動（しゅどう）コピーする"):
        st.code(submission_text, language=None)

# Google Classroom起動ボタン（常に提出セクションに表示）
st.markdown(
    "<p>② <ruby>下<rt>した</rt></ruby>のボタンからGoogle Classroomを<ruby>起動<rt>きどう</rt></ruby>して<ruby>提出<rt>ていしゅつ</rt></ruby>してください。</p>",
    unsafe_allow_html=True
)
st.markdown(
    f"""
    <div class="classroom-btn-wrap">
      <a class="classroom-btn" href="{CLASSROOM_URL}" target="_blank" rel="noopener noreferrer">
        Google Classroomを<ruby>起動<rt>きどう</rt></ruby>する（<ruby>提出画面<rt>ていしゅつがめん</rt></ruby>へ）
      </a>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("---")
st.button("入力（にゅうりょく）をすべてリセットする", on_click=reset_all)
