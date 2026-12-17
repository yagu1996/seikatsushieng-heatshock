import re
from datetime import datetime
import streamlit as st

st.set_page_config(
    page_title="第7回 確認テスト（回想法とコミュニケーション）",
    page_icon="📝",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# 強制ライトモード＆ルビ表示最適化CSS
st.markdown(
    """
    <style>
    :root {
        color-scheme: light !important;
        --primary-color: #2563eb !important;
        --background-color: #ffffff !important;
        --secondary-background-color: #f8fafc !important;
        --text-color: #0f172a !important;
    }
    html, body, .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stHeader"],
    [data-testid="stToolbar"],
    [data-testid="stBottom"],
    section.main {
        background-color: #ffffff !important;
        color: #0f172a !important;
    }
    [data-testid="stSidebar"] {
        background-color: #f8fafc !important;
        color: #0f172a !important;
    }
    /* すべてのテキスト要素を濃い色(#0f172a)に固定 */
    [data-testid="stAppViewContainer"] h1,
    [data-testid="stAppViewContainer"] h2,
    [data-testid="stAppViewContainer"] h3,
    [data-testid="stAppViewContainer"] h4,
    [data-testid="stAppViewContainer"] h5,
    [data-testid="stAppViewContainer"] h6,
    [data-testid="stAppViewContainer"] p,
    [data-testid="stAppViewContainer"] li,
    [data-testid="stAppViewContainer"] ol,
    [data-testid="stAppViewContainer"] ul,
    [data-testid="stAppViewContainer"] small,
    [data-testid="stAppViewContainer"] strong,
    [data-testid="stAppViewContainer"] label,
    [data-testid="stMarkdownContainer"],
    [data-testid="stMarkdownContainer"] * {
        color: #0f172a !important;
    }
    /* ラジオボタン・チェックボックスの選択肢ラベルを確実に濃色＋枠付きにする */
    div[data-testid="stRadio"] *,
    div[data-testid="stCheckbox"] *,
    .stRadio label,
    .stRadio label span,
    .stRadio label p,
    .stRadio div[role="radiogroup"] label,
    .stRadio div[role="radiogroup"] p,
    .stCheckbox label,
    .stCheckbox label span,
    .stCheckbox label p {
        color: #0f172a !important;
    }
    div[data-testid="stRadio"] label,
    div[data-testid="stCheckbox"] label {
        background-color: #f8fafc !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 8px !important;
        padding: 0.35rem 0.75rem !important;
        margin-right: 0.4rem !important;
    }
    /* テキスト入力・セレクトボックス */
    .stTextInput input,
    .stTextArea textarea,
    .stSelectbox div[data-baseweb="select"] > div {
        background-color: #ffffff !important;
        color: #0f172a !important;
        border: 1px solid #94a3b8 !important;
        -webkit-text-fill-color: #0f172a !important;
    }
    .stTextInput input::placeholder,
    .stTextArea textarea::placeholder {
        color: #64748b !important;
        -webkit-text-fill-color: #64748b !important;
    }
    /* プライマリボタン（白文字 on 青背景） */
    button[kind="primary"],
    button[data-testid="baseButton-primary"],
    .stButton > button[kind="primary"] {
        background-color: #2563eb !important;
        color: #ffffff !important;
        border: none !important;
    }
    button[kind="primary"] *,
    button[data-testid="baseButton-primary"] *,
    .stButton > button[kind="primary"] * {
        color: #ffffff !important;
    }
    /* セカンダリ・ダウンロードボタン（濃色文字 on 明背景） */
    button[kind="secondary"],
    button[data-testid="baseButton-secondary"],
    div[data-testid="stDownloadButton"] button {
        background-color: #f1f5f9 !important;
        color: #0f172a !important;
        border: 1px solid #94a3b8 !important;
    }
    button[kind="secondary"] *,
    button[data-testid="baseButton-secondary"] *,
    div[data-testid="stDownloadButton"] button * {
        color: #0f172a !important;
    }
    /* コードブロック（提出用テキスト） */
    div[data-testid="stCode"],
    div[data-testid="stCode"] pre,
    div[data-testid="stCode"] code {
        background-color: #f1f5f9 !important;
        color: #0f172a !important;
        border-color: #cbd5e1 !important;
    }
    div[data-testid="stCode"] button {
        color: #0f172a !important;
        background-color: #e2e8f0 !important;
    }
    /* インラインコード */
    .guide-box code, p code, li code {
        background-color: #e2e8f0 !important;
        color: #0f172a !important;
        padding: 0.1rem 0.35rem !important;
        border-radius: 4px !important;
    }
    /* Expander */
    div[data-testid="stExpander"],
    div[data-testid="stExpander"] details,
    div[data-testid="stExpander"] summary {
        background-color: #ffffff !important;
        color: #0f172a !important;
        border-color: #cbd5e1 !important;
    }
    div[data-testid="stExpander"] summary * {
        color: #0f172a !important;
    }
    /* カード類 */
    .title-box {
        background: linear-gradient(135deg, #eff6ff 0%, #f0fdf4 100%) !important;
        border: 1px solid #bfdbfe !important;
        border-left: 6px solid #2563eb !important;
        border-radius: 10px;
        padding: 1.1rem 1.3rem;
        margin-bottom: 1.2rem;
        line-height: 2.2;
        color: #0f172a !important;
    }
    .q-card {
        background-color: #f8fafc !important;
        border: 1px solid #e2e8f0 !important;
        border-left: 5px solid #0284c7 !important;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        margin-top: 1.2rem;
        margin-bottom: 0.5rem;
        line-height: 2.25;
        font-size: 1.03rem;
        color: #0f172a !important;
    }
    .opt-list {
        margin-top: 0.6rem;
        padding-left: 0.2rem;
        line-height: 2.25;
    }
    .opt-item {
        background-color: #ffffff !important;
        border: 1px solid #e2e8f0 !important;
        border-radius: 6px;
        padding: 0.45rem 0.8rem;
        margin-bottom: 0.4rem;
        color: #0f172a !important;
    }
    .guide-box {
        background-color: #f0fdf4 !important;
        border: 1px solid #bbf7d0 !important;
        border-left: 5px solid #16a34a !important;
        border-radius: 8px;
        padding: 1rem 1.2rem;
        margin-top: 0.8rem;
        margin-bottom: 1rem;
        line-height: 2.2;
        color: #0f172a !important;
    }
    .result-ok {
        background-color: #f0fdf4 !important;
        border-left: 5px solid #16a34a !important;
        padding: 0.7rem 1rem;
        border-radius: 6px;
        margin-bottom: 0.6rem;
        line-height: 2.15;
        color: #0f172a !important;
    }
    .result-ng {
        background-color: #fef2f2 !important;
        border-left: 5px solid #dc2626 !important;
        padding: 0.7rem 1rem;
        border-radius: 6px;
        margin-bottom: 0.6rem;
        line-height: 2.15;
        color: #0f172a !important;
    }
    ruby {
        ruby-position: over;
    }
    ruby rt {
        font-size: 0.62em;
        color: #334155 !important;
        font-weight: normal;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# 問題データ（全漢字に <ruby> を付与）
# ==============================================================================
QUESTIONS = [
    {
        "id": "Q1",
        "type": "single",
        "question_html": (
            "<ruby>高齢者<rt>こうれいしゃ</rt></ruby>ケアにおける「<ruby>回想法<rt>かいそうほう</rt></ruby>」の"
            "<ruby>主<rt>おも</rt></ruby>な<ruby>目的<rt>もくてき</rt></ruby>・<ruby>効果<rt>こうか</rt></ruby>として、"
            "<ruby>最<rt>もっと</rt></ruby>も<ruby>適切<rt>てきせつ</rt></ruby>なものはどれですか？"
        ),
        "question_plain": "高齢者ケアにおける「回想法」の主な目的・効果として、最も適切なものはどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>昔<rt>むかし</rt></ruby>の<ruby>厳<rt>きび</rt></ruby>しい<ruby>労働<rt>ろうどう</rt></ruby>を<ruby>再現<rt>さいげん</rt></ruby>して<ruby>体験<rt>たいけん</rt></ruby>させることで、<ruby>体<rt>からだ</rt></ruby>の<ruby>筋力<rt>きんりょく</rt></ruby>を<ruby>限界<rt>げんかい</rt></ruby>まで<ruby>鍛<rt>きた</rt></ruby>え<ruby>直<rt>なお</rt></ruby>す。",
                "plain": "昔の厳しい労働を再現して体験させることで、体の筋力を限界まで鍛え直す。",
            },
            {
                "key": "B",
                "html": "<ruby>最新<rt>さいしん</rt></ruby>のデジタル<ruby>機器<rt>きき</rt></ruby>の<ruby>操作<rt>そうさ</rt></ruby><ruby>方法<rt>ほうほう</rt></ruby>を<ruby>覚<rt>おぼ</rt></ruby>えてもらい、<ruby>現代<rt>げんだい</rt></ruby>の<ruby>生活<rt>せいかつ</rt></ruby>に<ruby>対応<rt>たいおう</rt></ruby>させる。",
                "plain": "最新のデジタル機器の操作方法を覚えてもらい、現代の生活に対応させる。",
            },
            {
                "key": "C",
                "html": "<ruby>昔<rt>むかし</rt></ruby>の<ruby>写真<rt>しゃしん</rt></ruby>や<ruby>道具<rt>どうぐ</rt></ruby>を<ruby>見<rt>み</rt></ruby>ながら<ruby>思<rt>おも</rt></ruby>い<ruby>出<rt>で</rt></ruby>を<ruby>語<rt>かた</rt></ruby>り<ruby>合<rt>あ</rt></ruby>い、<ruby>心<rt>こころ</rt></ruby>の<ruby>安定<rt>あんてい</rt></ruby>や<ruby>脳<rt>のう</rt></ruby>の<ruby>活性化<rt>かっせいか</rt></ruby>を<ruby>図<rt>はか</rt></ruby>る。",
                "plain": "昔の写真や道具を見ながら思い出を語り合い、心の安定や脳の活性化を図る。",
            },
            {
                "key": "D",
                "html": "<ruby>過去<rt>かこ</rt></ruby>の<ruby>記憶<rt>きおく</rt></ruby>が<ruby>正確<rt>せいかく</rt></ruby>かどうかをテストし、<ruby>間違<rt>まちが</rt></ruby>いをその<ruby>場<rt>ば</rt></ruby>で<ruby>正<rt>ただ</rt></ruby>して<ruby>記憶力<rt>きおくりょく</rt></ruby>を<ruby>鍛<rt>きた</rt></ruby>える。",
                "plain": "過去の記憶が正確かどうかをテストし、間違いをその場で正して記憶力を鍛える。",
            },
        ],
        "answer": ["C"],
        "explanation_html": "<ruby>回想法<rt>かいそうほう</rt></ruby>は<ruby>記憶<rt>きおく</rt></ruby>のテストではなく、<ruby>昔<rt>むかし</rt></ruby>の<ruby>話<rt>はなし</rt></ruby>を<ruby>楽<rt>たの</rt></ruby>しんで<ruby>心<rt>こころ</rt></ruby>を<ruby>落<rt>お</rt></ruby>ち<ruby>着<rt>つ</rt></ruby>かせるケアです。",
    },
    {
        "id": "Q2",
        "type": "multi",
        "question_html": (
            "<ruby>日本<rt>にほん</rt></ruby>の<ruby>介護<rt>かいご</rt></ruby><ruby>現場<rt>げんば</rt></ruby>の<ruby>回想法<rt>かいそうほう</rt></ruby>で"
            "<ruby>活用<rt>かつよう</rt></ruby>される「<ruby>昔<rt>むかし</rt></ruby>の<ruby>道具<rt>どうぐ</rt></ruby>や<ruby>写真<rt>しゃしん</rt></ruby>」の"
            "<ruby>例<rt>れい</rt></ruby>として、<ruby>当<rt>あ</rt></ruby>てはまるものをすべて<ruby>選<rt>えら</rt></ruby>びなさい。"
        ),
        "question_plain": "日本の介護現場の回想法で活用される「昔の道具や写真」の例として、当てはまるものをすべて選びなさい。",
        "options": [
            {
                "key": "A",
                "html": "<ruby>複雑<rt>ふくざつ</rt></ruby>なプログラミング<ruby>用<rt>よう</rt></ruby><ruby>教材<rt>きょうざい</rt></ruby>",
                "plain": "複雑なプログラミング用教材",
            },
            {
                "key": "B",
                "html": "お<ruby>手玉<rt>てだま</rt></ruby>やけん<ruby>玉<rt>だま</rt></ruby>などの<ruby>伝統的<rt>でんとうてき</rt></ruby>な<ruby>遊<rt>あそ</rt></ruby>び<ruby>道具<rt>どうぐ</rt></ruby>",
                "plain": "お手玉やけん玉などの伝統的な遊び道具",
            },
            {
                "key": "C",
                "html": "<ruby>昭和<rt>しょうわ</rt></ruby><ruby>時代<rt>じだい</rt></ruby>の<ruby>風景<rt>ふうけい</rt></ruby>や<ruby>暮<rt>く</rt></ruby>らしが<ruby>写<rt>うつ</rt></ruby>った<ruby>写真<rt>しゃしん</rt></ruby>",
                "plain": "昭和時代の風景や暮らしが写った写真",
            },
            {
                "key": "D",
                "html": "<ruby>最新型<rt>さいしんがた</rt></ruby>のスマートフォンやVRゴーグル",
                "plain": "最新型のスマートフォンやVRゴーグル",
            },
        ],
        "answer": ["B", "C"],
        "explanation_html": "お<ruby>手玉<rt>てだま</rt></ruby>・けん<ruby>玉<rt>だま</rt></ruby>・<ruby>昭和<rt>しょうわ</rt></ruby>の<ruby>写真<rt>しゃしん</rt></ruby>など、<ruby>高齢者<rt>こうれいしゃ</rt></ruby>が<ruby>昔<rt>むかし</rt></ruby><ruby>慣<rt>な</rt></ruby>れ<ruby>親<rt>した</rt></ruby>しんだものが<ruby>有効<rt>ゆうこう</rt></ruby>です。",
    },
    {
        "id": "Q3",
        "type": "single",
        "question_html": (
            "<ruby>回想法<rt>かいそうほう</rt></ruby>の<ruby>最中<rt>さいちゅう</rt></ruby>に、"
            "<ruby>認知症<rt>にんちしょう</rt></ruby>の<ruby>利用者<rt>りようしゃ</rt></ruby>が「<ruby>昔<rt>むかし</rt></ruby>、ここに"
            "<ruby>大<rt>おお</rt></ruby>きな<ruby>川<rt>かわ</rt></ruby>が<ruby>流<rt>なが</rt></ruby>れていたんだ」と"
            "<ruby>現実<rt>げんじつ</rt></ruby>とは<ruby>異<rt>こと</rt></ruby>なることを<ruby>話<rt>はな</rt></ruby>しました。"
            "<ruby>支援者<rt>しえんしゃ</rt></ruby>の<ruby>対応<rt>たいおう</rt></ruby>として<ruby>最<rt>もっと</rt></ruby>も<ruby>適切<rt>てきせつ</rt></ruby>なものはどれですか？"
        ),
        "question_plain": "回想法の最中に、認知症の利用者が「昔、ここに大きな川が流れていたんだ」と現実とは異なることを話しました。支援者の対応として最も適切なものはどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>話<rt>はなし</rt></ruby>の<ruby>正確性<rt>せいかくせい</rt></ruby>に<ruby>欠<rt>か</rt></ruby>けるため、<ruby>途中<rt>とちゅう</rt></ruby>で<ruby>話<rt>はなし</rt></ruby>を<ruby>打<rt>う</rt></ruby>ち<ruby>切<rt>き</rt></ruby>って<ruby>別<rt>べつ</rt></ruby>の<ruby>参加者<rt>さんかしゃ</rt></ruby>に<ruby>交代<rt>こうたい</rt></ruby>する。",
                "plain": "話の正確性に欠けるため、途中で話を打ち切って別の参加者に交代する。",
            },
            {
                "key": "B",
                "html": "<ruby>正<rt>ただ</rt></ruby>しい<ruby>歴史的<rt>れきしてき</rt></ruby><ruby>事実<rt>じじつ</rt></ruby>を<ruby>理解<rt>りかい</rt></ruby>してもらうため、<ruby>当時<rt>とうじ</rt></ruby>の<ruby>地図<rt>ちず</rt></ruby>を<ruby>見<rt>み</rt></ruby>せて<ruby>説明<rt>せつめい</rt></ruby>する。",
                "plain": "正しい歴史的事実を理解してもらうため、当時の地図を見せて説明する。",
            },
            {
                "key": "C",
                "html": "「そうだったのですね」と<ruby>肯定的<rt>こうていてき</rt></ruby>に<ruby>受<rt>う</rt></ruby>け<ruby>止<rt>と</rt></ruby>め、その<ruby>方<rt>かた</rt></ruby>の<ruby>思<rt>おも</rt></ruby>い<ruby>出<rt>で</rt></ruby>や<ruby>気持<rt>きも</rt></ruby>ちに<ruby>寄<rt>よ</rt></ruby>り<ruby>添<rt>そ</rt></ruby>って<ruby>耳<rt>みみ</rt></ruby>を<ruby>傾<rt>かたむ</rt></ruby>ける。",
                "plain": "「そうだったのですね」と肯定的に受け止め、その方の思い出や気持ちに寄り添って耳を傾ける。",
            },
            {
                "key": "D",
                "html": "「いいえ、ここに<ruby>川<rt>かわ</rt></ruby>はありませんでしたよ」と<ruby>即座<rt>そくざ</rt></ruby>に<ruby>間違<rt>まちが</rt></ruby>いを<ruby>訂正<rt>ていせい</rt></ruby>する。",
                "plain": "「いいえ、ここに川はありませんでしたよ」と即座に間違いを訂正する。",
            },
        ],
        "answer": ["C"],
        "explanation_html": "<ruby>事実<rt>じじつ</rt></ruby>と<ruby>違<rt>ちが</rt></ruby>っても<ruby>否定<rt>ひてい</rt></ruby>せず、<ruby>相手<rt>あいて</rt></ruby>の<ruby>気持<rt>きも</rt></ruby>ちに<ruby>寄<rt>よ</rt></ruby>り<ruby>添<rt>そ</rt></ruby>って<ruby>聴<rt>き</rt></ruby>くことが<ruby>大切<rt>たいせつ</rt></ruby>です。",
    },
    {
        "id": "Q4",
        "type": "single",
        "question_html": (
            "<ruby>認知症<rt>にんちしょう</rt></ruby>の<ruby>方<rt>かた</rt></ruby>を<ruby>対象<rt>たいしょう</rt></ruby>としたアクティビティを"
            "<ruby>実施<rt>じっし</rt></ruby>する<ruby>際<rt>さい</rt></ruby>、<ruby>進行役<rt>しんこうやく</rt></ruby>が"
            "<ruby>最<rt>もっと</rt></ruby>も<ruby>大切<rt>たいせつ</rt></ruby>にすべき<ruby>姿勢<rt>しせい</rt></ruby>はどれですか？"
        ),
        "question_plain": "認知症の方を対象としたアクティビティを実施する際、進行役が最も大切にすべき姿勢はどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>発言<rt>はつげん</rt></ruby>や<ruby>動作<rt>どうさ</rt></ruby>が<ruby>間違<rt>まちが</rt></ruby>っている<ruby>場合<rt>ばあい</rt></ruby>は、<ruby>正<rt>ただ</rt></ruby>しくできるようになるまで<ruby>練習<rt>れんしゅう</rt></ruby>させる。",
                "plain": "発言や動作が間違っている場合は、正しくできるようになるまで練習させる。",
            },
            {
                "key": "B",
                "html": "あらかじめ<ruby>決<rt>き</rt></ruby>めたルールや<ruby>手順<rt>てじゅん</rt></ruby>を<ruby>厳格<rt>げんかく</rt></ruby>に<ruby>守<rt>まも</rt></ruby>らせ、やり<ruby>直<rt>なお</rt></ruby>しをさせる。",
                "plain": "あらかじめ決めたルールや手順を厳格に守らせ、やり直しをさせる。",
            },
            {
                "key": "C",
                "html": "<ruby>正確<rt>せいかく</rt></ruby>さや<ruby>上手<rt>じょうず</rt></ruby>さよりも、<ruby>楽<rt>たの</rt></ruby>しさや<ruby>成功<rt>せいこう</rt></ruby><ruby>体験<rt>たいけん</rt></ruby>を<ruby>優先<rt>ゆうせん</rt></ruby>し、<ruby>肯定的<rt>こうていてき</rt></ruby>な<ruby>声<rt>こえ</rt></ruby>かけをする。",
                "plain": "正確さや上手さよりも、楽しさや成功体験を優先し、肯定的な声かけをする。",
            },
            {
                "key": "D",
                "html": "<ruby>参加者<rt>さんかしゃ</rt></ruby><ruby>同士<rt>どうし</rt></ruby>を<ruby>競<rt>きそ</rt></ruby>わせ、1<ruby>位<rt>い</rt></ruby>になった<ruby>人<rt>ひと</rt></ruby>だけを<ruby>大<rt>おお</rt></ruby>きく<ruby>褒<rt>ほ</rt></ruby>める。",
                "plain": "参加者同士を競わせ、1位になった人だけを大きく褒める。",
            },
        ],
        "answer": ["C"],
        "explanation_html": "<ruby>正確<rt>せいかく</rt></ruby>さより「<ruby>楽<rt>たの</rt></ruby>しさ」と「<ruby>成功<rt>せいこう</rt></ruby><ruby>体験<rt>たいけん</rt></ruby>」を<ruby>優先<rt>ゆうせん</rt></ruby>します。",
    },
    {
        "id": "Q5",
        "type": "multi",
        "question_html": (
            "<ruby>回想法<rt>かいそうほう</rt></ruby>を<ruby>実施<rt>じっし</rt></ruby>することで<ruby>期待<rt>きたい</rt></ruby>できる"
            "<ruby>利用者<rt>りようしゃ</rt></ruby>への<ruby>良<rt>よ</rt></ruby>い<ruby>変化<rt>へんか</rt></ruby>や<ruby>効果<rt>こうか</rt></ruby>として、"
            "<ruby>適切<rt>てきせつ</rt></ruby>なものをすべて<ruby>選<rt>えら</rt></ruby>びなさい。"
        ),
        "question_plain": "回想法を実施することで期待できる利用者への良い変化や効果として、適切なものをすべて選びなさい。",
        "options": [
            {
                "key": "A",
                "html": "<ruby>認知症<rt>にんちしょう</rt></ruby>などの<ruby>疾患<rt>しっかん</rt></ruby>が<ruby>即座<rt>そくざ</rt></ruby>に<ruby>根治<rt>こんち</rt></ruby>し、すべての<ruby>障害<rt>しょうがい</rt></ruby>が<ruby>消失<rt>しょうしつ</rt></ruby>する。",
                "plain": "認知症などの疾患が即座に根治し、すべての障害が消失する。",
            },
            {
                "key": "B",
                "html": "<ruby>自分<rt>じぶん</rt></ruby>の<ruby>人生<rt>じんせい</rt></ruby>や<ruby>経験<rt>けいけん</rt></ruby>を<ruby>誇<rt>ほこ</rt></ruby>らしく<ruby>思<rt>おも</rt></ruby>い、<ruby>生活<rt>せいかつ</rt></ruby>への<ruby>意欲<rt>いよく</rt></ruby>や<ruby>自己肯定感<rt>じここうていかん</rt></ruby>が<ruby>高<rt>たか</rt></ruby>まる。",
                "plain": "自分の人生や経験を誇らしく思い、生活への意欲や自己肯定感が高まる。",
            },
            {
                "key": "C",
                "html": "<ruby>懐<rt>なつ</rt></ruby>かしい<ruby>話<rt>はなし</rt></ruby>を<ruby>通<rt>つう</rt></ruby>じて<ruby>心<rt>こころ</rt></ruby>が<ruby>落<rt>お</rt></ruby>ち<ruby>着<rt>つ</rt></ruby>き、<ruby>情緒<rt>じょうちょ</rt></ruby>が<ruby>安定<rt>あんてい</rt></ruby>する。",
                "plain": "懐かしい話を通じて心が落ち着き、情緒が安定する。",
            },
            {
                "key": "D",
                "html": "<ruby>思<rt>おも</rt></ruby>い<ruby>出<rt>で</rt></ruby>を<ruby>他者<rt>たしゃ</rt></ruby>に<ruby>伝<rt>つた</rt></ruby>えることで、<ruby>自然<rt>しぜん</rt></ruby>な<ruby>会話<rt>かいわ</rt></ruby>や<ruby>交流<rt>こうりゅう</rt></ruby>が<ruby>生<rt>う</rt></ruby>まれる。",
                "plain": "思い出を他者に伝えることで、自然な会話や交流が生まれる。",
            },
        ],
        "answer": ["B", "C", "D"],
        "explanation_html": "<ruby>自己肯定感<rt>じここうていかん</rt></ruby>の<ruby>向上<rt>こうじょう</rt></ruby>・<ruby>情緒<rt>じょうちょ</rt></ruby>の<ruby>安定<rt>あんてい</rt></ruby>・<ruby>交流<rt>こうりゅう</rt></ruby><ruby>促進<rt>そくしん</rt></ruby>が<ruby>期待<rt>きたい</rt></ruby>できます（<ruby>疾患<rt>しっかん</rt></ruby>が<ruby>即座<rt>そくざ</rt></ruby>に<ruby>根治<rt>こんち</rt></ruby>するわけではありません）。",
    },
    {
        "id": "Q6",
        "type": "single",
        "question_html": (
            "<ruby>留学生<rt>りゅうがくせい</rt></ruby>が<ruby>母国<rt>ぼこく</rt></ruby>の<ruby>昔<rt>むかし</rt></ruby>の<ruby>遊<rt>あそ</rt></ruby>びや"
            "<ruby>道具<rt>どうぐ</rt></ruby>を<ruby>日本<rt>にほん</rt></ruby>の<ruby>高齢者<rt>こうれいしゃ</rt></ruby>に<ruby>紹介<rt>しょうかい</rt></ruby>する"
            "（<ruby>異文化交流<rt>いぶんかこうりゅう</rt></ruby>アレンジ）<ruby>際<rt>さい</rt></ruby>、<ruby>効果的<rt>こうかてき</rt></ruby>な"
            "<ruby>進<rt>すす</rt></ruby>め<ruby>方<rt>かた</rt></ruby>はどれですか？"
        ),
        "question_plain": "留学生が母国の昔の遊びや道具を日本の高齢者に紹介する（異文化交流アレンジ）際、効果的な進め方はどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>道具<rt>どうぐ</rt></ruby>の<ruby>使<rt>つか</rt></ruby>い<ruby>方<rt>かた</rt></ruby>を<ruby>間違<rt>まちが</rt></ruby>えた<ruby>高齢者<rt>こうれいしゃ</rt></ruby>を「ルール<ruby>違反<rt>いはん</rt></ruby>です」と<ruby>注意<rt>ちゅうい</rt></ruby>する。",
                "plain": "道具の使い方を間違えた高齢者を「ルール違反です」と注意する。",
            },
            {
                "key": "B",
                "html": "<ruby>日本<rt>にほん</rt></ruby>の<ruby>文化<rt>ぶんか</rt></ruby>には<ruby>触<rt>ふ</rt></ruby>れず、<ruby>母国<rt>ぼこく</rt></ruby>の<ruby>文化<rt>ぶんか</rt></ruby>の<ruby>優<rt>すぐ</rt></ruby>れている<ruby>点<rt>てん</rt></ruby>だけをアピールする。",
                "plain": "日本の文化には触れず、母国の文化の優れている点だけをアピールする。",
            },
            {
                "key": "C",
                "html": "「<ruby>日本<rt>にほん</rt></ruby>の〇〇と<ruby>少<rt>すこ</rt></ruby>し<ruby>似<rt>に</rt></ruby>ていますね」など<ruby>共通点<rt>きょうつうてん</rt></ruby>や<ruby>違<rt>ちが</rt></ruby>いを<ruby>楽<rt>たの</rt></ruby>しみながら<ruby>話題<rt>わだい</rt></ruby>を<ruby>広<rt>ひろ</rt></ruby>げる。",
                "plain": "「日本の〇〇と少し似ていますね」など共通点や違いを楽しみながら話題を広げる。",
            },
            {
                "key": "D",
                "html": "<ruby>高齢者<rt>こうれいしゃ</rt></ruby>がルールを<ruby>覚<rt>おぼ</rt></ruby>えるまで、<ruby>母国<rt>ぼこく</rt></ruby>の<ruby>言葉<rt>ことば</rt></ruby>だけで<ruby>何度<rt>なんど</rt></ruby>も<ruby>説明<rt>せつめい</rt></ruby>する。",
                "plain": "高齢者がルールを覚えるまで、母国の言葉だけで何度も説明する。",
            },
        ],
        "answer": ["C"],
        "explanation_html": "<ruby>日本<rt>にほん</rt></ruby>の<ruby>遊<rt>あそ</rt></ruby>びとの<ruby>共通点<rt>きょうつうてん</rt></ruby>を<ruby>伝<rt>つた</rt></ruby>えることで、<ruby>親<rt>した</rt></ruby>しみやすくなります。",
    },
    {
        "id": "Q7",
        "type": "multi",
        "question_html": (
            "<ruby>高齢者<rt>こうれいしゃ</rt></ruby>に<ruby>伝<rt>つた</rt></ruby>わりやすい「やさしい<ruby>日本語<rt>にほんご</rt></ruby>」や"
            "ファシリテーション（<ruby>進行<rt>しんこう</rt></ruby>）<ruby>技術<rt>ぎじゅつ</rt></ruby>として"
            "<ruby>適切<rt>てきせつ</rt></ruby>なものをすべて<ruby>選<rt>えら</rt></ruby>びなさい。"
        ),
        "question_plain": "高齢者に伝わりやすい「やさしい日本語」やファシリテーション（進行）技術として適切なものをすべて選びなさい。",
        "options": [
            {
                "key": "A",
                "html": "<ruby>一度<rt>いちど</rt></ruby>に3つ<ruby>以上<rt>いじょう</rt></ruby>の<ruby>複雑<rt>ふくざつ</rt></ruby>な<ruby>手順<rt>てじゅん</rt></ruby>や<ruby>指示<rt>しじ</rt></ruby>をまとめて<ruby>伝<rt>つた</rt></ruby>える。",
                "plain": "一度に3つ以上の複雑な手順や指示をまとめて伝える。",
            },
            {
                "key": "B",
                "html": "<ruby>相手<rt>あいて</rt></ruby>の<ruby>話<rt>はなし</rt></ruby>を<ruby>最後<rt>さいご</rt></ruby>まで<ruby>途中<rt>とちゅう</rt></ruby>で<ruby>遮<rt>さえぎ</rt></ruby>らずに<ruby>聴<rt>き</rt></ruby>く（<ruby>傾聴<rt>けいちょう</rt></ruby>する）。",
                "plain": "相手の話を最後まで途中で遮らずに聴く（傾聴する）。",
            },
            {
                "key": "C",
                "html": "<ruby>聞<rt>き</rt></ruby>き<ruby>取<rt>と</rt></ruby>りやすい<ruby>声<rt>こえ</rt></ruby>の<ruby>高<rt>たか</rt></ruby>さ・ゆっくりとしたスピードで、<ruby>短<rt>みじか</rt></ruby>く<ruby>具体的<rt>ぐたいてき</rt></ruby>なフレーズを<ruby>使<rt>つか</rt></ruby>う。",
                "plain": "聞き取りやすい声の高さ・ゆっくりとしたスピードで、短く具体的なフレーズを使う。",
            },
            {
                "key": "D",
                "html": "<ruby>笑顔<rt>えがお</rt></ruby>やアイコンタクト、うなずきなどの<ruby>非言語<rt>ひげんご</rt></ruby>コミュニケーションを<ruby>積極的<rt>せっきょくてき</rt></ruby>に<ruby>取<rt>と</rt></ruby>り<ruby>入<rt>い</rt></ruby>れる。",
                "plain": "笑顔やアイコンタクト、うなずきなどの非言語コミュニケーションを積極的に取り入れる。",
            },
        ],
        "answer": ["B", "C", "D"],
        "explanation_html": "1<ruby>文<rt>ぶん</rt></ruby>1<ruby>指示<rt>しじ</rt></ruby>・<ruby>傾聴<rt>けいちょう</rt></ruby>・<ruby>非言語<rt>ひげんご</rt></ruby>コミュニケーションが<ruby>基本<rt>きほん</rt></ruby>です。",
    },
    {
        "id": "Q8",
        "type": "single",
        "question_html": (
            "お<ruby>手玉<rt>てだま</rt></ruby>や<ruby>折<rt>お</rt></ruby>り<ruby>紙<rt>がみ</rt></ruby>など"
            "「<ruby>手先<rt>てさき</rt></ruby>を<ruby>使<rt>つか</rt></ruby>う<ruby>創作<rt>そうさく</rt></ruby>・<ruby>感覚的<rt>かんかくてき</rt></ruby>アクティビティ」が"
            "<ruby>脳<rt>のう</rt></ruby>に<ruby>与<rt>あた</rt></ruby>える<ruby>効果<rt>こうか</rt></ruby>として、"
            "<ruby>最<rt>もっと</rt></ruby>も<ruby>当<rt>あ</rt></ruby>てはまるものはどれですか？"
        ),
        "question_plain": "お手玉や折り紙など「手先を使う創作・感覚的アクティビティ」が脳に与える効果として、最も当てはまるものはどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>指先<rt>ゆびさき</rt></ruby>を<ruby>細<rt>こま</rt></ruby>かく<ruby>動<rt>うご</rt></ruby>かすことで<ruby>脳<rt>のう</rt></ruby>の<ruby>広<rt>ひろ</rt></ruby>い<ruby>範囲<rt>はんい</rt></ruby>が<ruby>刺激<rt>しげき</rt></ruby>され、<ruby>記憶力<rt>きおくりょく</rt></ruby>や<ruby>集中力<rt>しゅうちゅうりょく</rt></ruby>の<ruby>維持<rt>いじ</rt></ruby>に<ruby>役立<rt>やくだ</rt></ruby>つ。",
                "plain": "指先を細かく動かすことで脳の広い範囲が刺激され、記憶力や集中力の維持に役立つ。",
            },
            {
                "key": "B",
                "html": "<ruby>手首<rt>てくび</rt></ruby>の<ruby>骨<rt>ほね</rt></ruby>を<ruby>硬<rt>かた</rt></ruby>くして、<ruby>怪我<rt>けが</rt></ruby>をしにくい<ruby>身体<rt>しんたい</rt></ruby>に<ruby>変<rt>か</rt></ruby>える。",
                "plain": "手首の骨を硬くして、怪我をしにくい身体に変える。",
            },
            {
                "key": "C",
                "html": "<ruby>完璧<rt>かんぺき</rt></ruby>な<ruby>作品<rt>さくひん</rt></ruby>を<ruby>作<rt>つく</rt></ruby>らなければいけないというプレッシャーで<ruby>脳<rt>のう</rt></ruby>を<ruby>鍛<rt>きた</rt></ruby>える。",
                "plain": "完璧な作品を作らなければいけないというプレッシャーで脳を鍛える。",
            },
            {
                "key": "D",
                "html": "<ruby>視覚<rt>しかく</rt></ruby>や<ruby>触覚<rt>しょっかく</rt></ruby>を<ruby>一切<rt>いっさい</rt></ruby><ruby>遮断<rt>しゃだん</rt></ruby>することで、<ruby>聴覚<rt>ちょうかく</rt></ruby>だけを<ruby>異常<rt>いじょう</rt></ruby>に<ruby>発達<rt>はったつ</rt></ruby>させる。",
                "plain": "視覚や触覚を一切遮断することで、聴覚だけを異常に発達させる。",
            },
        ],
        "answer": ["A"],
        "explanation_html": "<ruby>指先<rt>ゆびさき</rt></ruby>の<ruby>運動<rt>うんどう</rt></ruby>は<ruby>脳<rt>のう</rt></ruby>の<ruby>活性化<rt>かっせいか</rt></ruby>と<ruby>達成感<rt>たっせいかん</rt></ruby>につながります。",
    },
    {
        "id": "Q9",
        "type": "single",
        "question_html": (
            "<ruby>模擬<rt>もぎ</rt></ruby>アクティビティの<ruby>実践<rt>じっせん</rt></ruby>において、"
            "<ruby>進行役<rt>しんこうやく</rt></ruby>（ファシリテーター）として"
            "「<ruby>改善<rt>かいぜん</rt></ruby>すべき<ruby>行動<rt>こうどう</rt></ruby>（<ruby>好<rt>この</rt></ruby>ましくない<ruby>行動<rt>こうどう</rt></ruby>）」はどれですか？"
        ),
        "question_plain": "模擬アクティビティの実践において、進行役（ファシリテーター）として「改善すべき行動（好ましくない行動）」はどれですか？",
        "options": [
            {
                "key": "A",
                "html": "<ruby>車椅子<rt>くるまいす</rt></ruby>の<ruby>方<rt>かた</rt></ruby>や<ruby>動<rt>うご</rt></ruby>きがゆっくりな<ruby>方<rt>かた</rt></ruby>に<ruby>合<rt>あ</rt></ruby>わせて、<ruby>用具<rt>ようぐ</rt></ruby>の<ruby>配置<rt>はいち</rt></ruby>や<ruby>進行<rt>しんこう</rt></ruby>スピードを<ruby>工夫<rt>くふう</rt></ruby>する。",
                "plain": "車椅子の方や動きがゆっくりな方に合わせて、用具の配置や進行スピードを工夫する。",
            },
            {
                "key": "B",
                "html": "<ruby>利用者<rt>りようしゃ</rt></ruby>が<ruby>発言<rt>はつげん</rt></ruby>した<ruby>際<rt>さい</rt></ruby>に「それは<ruby>違<rt>ちが</rt></ruby>いますよ」と<ruby>否定<rt>ひてい</rt></ruby>し、<ruby>会話<rt>かいわ</rt></ruby>を<ruby>打<rt>う</rt></ruby>ち<ruby>切<rt>き</rt></ruby>ってしまう。",
                "plain": "利用者が発言した際に「それは違いますよ」と否定し、会話を打ち切ってしまう。",
            },
            {
                "key": "C",
                "html": "<ruby>全体<rt>ぜんたい</rt></ruby>が<ruby>見渡<rt>みわた</rt></ruby>せる<ruby>立<rt>た</rt></ruby>ち<ruby>位置<rt>いち</rt></ruby>を<ruby>意識<rt>いしき</rt></ruby>し、<ruby>参加者<rt>さんかしゃ</rt></ruby><ruby>全員<rt>ぜんいん</rt></ruby>に<ruby>視線<rt>しせん</rt></ruby>を<ruby>配<rt>くば</rt></ruby>りながら<ruby>声<rt>こえ</rt></ruby>かけを<ruby>行<rt>おこな</rt></ruby>う。",
                "plain": "全体が見渡せる立ち位置を意識し、参加者全員に視線を配りながら声かけを行う。",
            },
            {
                "key": "D",
                "html": "<ruby>笑顔<rt>えがお</rt></ruby>とハキハキとしたトーンで<ruby>話<rt>はな</rt></ruby>し、<ruby>参加者<rt>さんかしゃ</rt></ruby>が<ruby>明<rt>あか</rt></ruby>るい<ruby>雰囲気<rt>ふんいき</rt></ruby>になるよう<ruby>盛<rt>も</rt></ruby>り<ruby>上<rt>あ</rt></ruby>げる。",
                "plain": "笑顔とハキハキとしたトーンで話し、参加者が明るい雰囲気になるよう盛り上げる。",
            },
        ],
        "answer": ["B"],
        "explanation_html": "<ruby>発言<rt>はつげん</rt></ruby>を<ruby>否定<rt>ひてい</rt></ruby>して<ruby>会話<rt>かいわ</rt></ruby>を<ruby>打<rt>う</rt></ruby>ち<ruby>切<rt>き</rt></ruby>ることはNGです。",
    },
    {
        "id": "Q10",
        "type": "multi",
        "question_html": (
            "<ruby>昔<rt>むかし</rt></ruby>の<ruby>生活<rt>せいかつ</rt></ruby><ruby>写真<rt>しゃしん</rt></ruby>"
            "（<ruby>昭和<rt>しょうわ</rt></ruby>の<ruby>街並<rt>まちな</rt></ruby>みや<ruby>家事<rt>かじ</rt></ruby>の<ruby>風景<rt>ふうけい</rt></ruby>など）を"
            "<ruby>見<rt>み</rt></ruby>せながら<ruby>会話<rt>かいわ</rt></ruby>を<ruby>広<rt>ひろ</rt></ruby>げる<ruby>際<rt>さい</rt></ruby>、"
            "<ruby>利用者<rt>りようしゃ</rt></ruby>の<ruby>思<rt>おも</rt></ruby>い<ruby>出<rt>で</rt></ruby>を"
            "<ruby>引<rt>ひ</rt></ruby>き<ruby>出<rt>だ</rt></ruby>す<ruby>問<rt>と</rt></ruby>いかけとして"
            "<ruby>適切<rt>てきせつ</rt></ruby>なものをすべて<ruby>選<rt>えら</rt></ruby>びなさい。"
        ),
        "question_plain": "昔の生活写真（昭和の街並みや家事の風景など）を見せながら会話を広げる際、利用者の思い出を引き出す問いかけとして適切なものをすべて選びなさい。",
        "options": [
            {
                "key": "A",
                "html": "「この<ruby>道具<rt>どうぐ</rt></ruby>、<ruby>昔<rt>むかし</rt></ruby><ruby>使<rt>つか</rt></ruby>ったことがありますか？どんな<ruby>風<rt>ふう</rt></ruby>に<ruby>使<rt>つか</rt></ruby>っていましたか？」",
                "plain": "「この道具、昔使ったことがありますか？どんな風に使っていましたか？」",
            },
            {
                "key": "B",
                "html": "「なぜこの<ruby>写真<rt>しゃしん</rt></ruby>を<ruby>思<rt>おも</rt></ruby>い<ruby>出<rt>だ</rt></ruby>せないのか、<ruby>論理的<rt>ろんりてき</rt></ruby>な<ruby>理由<rt>りゆう</rt></ruby>を<ruby>説明<rt>せつめい</rt></ruby>してください。」",
                "plain": "「なぜこの写真を思い出せないのか、論理的な理由を説明してください。」",
            },
            {
                "key": "C",
                "html": "「<ruby>懐<rt>なつ</rt></ruby>かしい<ruby>風景<rt>ふうけい</rt></ruby>ですね。この<ruby>頃<rt>ころ</rt></ruby>はどんなお<ruby>仕事<rt>しごと</rt></ruby>をされていたのですか？」",
                "plain": "「懐かしい風景ですね。この頃はどんなお仕事をされていたのですか？」",
            },
            {
                "key": "D",
                "html": "「この<ruby>写真<rt>しゃしん</rt></ruby>に<ruby>写<rt>うつ</rt></ruby>っている<ruby>人物<rt>じんぶつ</rt></ruby>の<ruby>生年月日<rt>せいねんがっぴ</rt></ruby>と<ruby>本名<rt>ほんみょう</rt></ruby>を<ruby>正確<rt>せいかく</rt></ruby>に<ruby>当<rt>あ</rt></ruby>ててください。」",
                "plain": "「この写真に写っている人物の生年月日と本名を正確に当ててください。」",
            },
        ],
        "answer": ["A", "C"],
        "explanation_html": "<ruby>相手<rt>あいて</rt></ruby>が<ruby>自由<rt>じゆう</rt></ruby>に<ruby>話<rt>はな</rt></ruby>しやすい<ruby>開<rt>ひら</rt></ruby>かれた<ruby>質問<rt>しつもん</rt></ruby>で<ruby>気持<rt>きも</rt></ruby>ちよく<ruby>思<rt>おも</rt></ruby>い<ruby>出<rt>で</rt></ruby>を<ruby>引<rt>ひ</rt></ruby>き<ruby>出<rt>だ</rt></ruby>します。",
    },
]

# ==============================================================================
# タイトル＆案内
# ==============================================================================
st.markdown(
    """
    <div class="title-box">
        <h2 style="margin:0;">📝 <ruby>第<rt>だい</rt></ruby>7<ruby>回<rt>かい</rt></ruby> <ruby>確認<rt>かくにん</rt></ruby>テスト（<ruby>回想法<rt>かいそうほう</rt></ruby>とコミュニケーション）</h2>
        <p style="margin:0.4rem 0 0 0;">
            すべての<ruby>問題<rt>もんだい</rt></ruby>に<ruby>答<rt>こた</rt></ruby>えて、Google Classroom（グーグル・クラスルーム）に
            <ruby>提出<rt>ていしゅつ</rt></ruby>しましょう。
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# 学生情報入力
# ==============================================================================
st.markdown(
    "### 👤 <ruby>学生<rt>がくせい</rt></ruby><ruby>情報<rt>じょうほう</rt></ruby>（<ruby>必須<rt>ひっす</rt></ruby>）",
    unsafe_allow_html=True,
)

col1, col2 = st.columns(2)
with col1:
    st.markdown("**<ruby>クラス<rt>くらす</rt></ruby>**", unsafe_allow_html=True)
    class_choice = st.radio(
        "くらす",
        ["26A", "26B", "そのほか"],
        horizontal=True,
        label_visibility="collapsed",
    )
    other_class = ""
    if class_choice == "そのほか":
        other_class = st.text_input("くらすめい を にゅうりょく", placeholder="例：26C")
    class_name = other_class.strip() if class_choice == "そのほか" else class_choice

with col2:
    st.markdown("**<ruby>学籍番号<rt>がくせきばんごう</rt></ruby>**", unsafe_allow_html=True)
    student_id = st.text_input(
        "がくせきばんごう",
        placeholder="例：260001",
        label_visibility="collapsed",
    )

st.markdown("**ニックネーム（または<ruby>氏名<rt>しめい</rt></ruby>）**", unsafe_allow_html=True)
nickname = st.text_input(
    "にっくねーむ",
    placeholder="例：ミン",
    label_visibility="collapsed",
)

st.divider()

# ==============================================================================
# 問題表示＆回答入力（全漢字 <ruby> 表示）
# ==============================================================================
st.markdown(
    "### 📋 <ruby>問題<rt>もんだい</rt></ruby>（<ruby>全<rt>ぜん</rt></ruby>10<ruby>問<rt>もん</rt></ruby>）",
    unsafe_allow_html=True,
)

user_answers = {}

for idx, q in enumerate(QUESTIONS, start=1):
    qtype_badge = (
        "1つえらぶ"
        if q["type"] == "single"
        else "あてはまるものをすべてえらぶ"
    )
    options_html = "".join(
        f'<div class="opt-item"><strong>{opt["key"]}.</strong> {opt["html"]}</div>'
        for opt in q["options"]
    )
    st.markdown(
        f"""
        <div class="q-card">
            <strong>【{q['id']}】</strong> {q['question_html']}
            <div class="opt-list">{options_html}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if q["type"] == "single":
        st.markdown(
            f"<small>▼ <strong>{q['id']}</strong> の<ruby>答<rt>こた</rt></ruby>えを<strong>1つ</strong><ruby>選<rt>えら</rt></ruby>んでください</small>",
            unsafe_allow_html=True,
        )
        ans = st.radio(
            f"{q['id']} の こたえ",
            ["A", "B", "C", "D"],
            horizontal=True,
            index=None,
            key=f"ans_{q['id']}",
            label_visibility="collapsed",
        )
        user_answers[q["id"]] = [ans] if ans else []
    else:
        st.markdown(
            f"<small>▼ <strong>{q['id']}</strong> の<ruby>答<rt>こた</rt></ruby>えを<strong>すべて</strong><ruby>選<rt>えら</rt></ruby>んでください</small>",
            unsafe_allow_html=True,
        )
        cols = st.columns(4)
        selected = []
        for c_idx, opt_key in enumerate(["A", "B", "C", "D"]):
            with cols[c_idx]:
                if st.checkbox(opt_key, key=f"ans_{q['id']}_{opt_key}"):
                    selected.append(opt_key)
        user_answers[q["id"]] = selected

st.divider()

# ==============================================================================
# 採点＆提出テキスト生成
# ==============================================================================
submit_btn = st.button("かいとう を けってい して ていしゅつよう テキスト を つくる", type="primary", use_container_width=True)

if submit_btn:
    missing_fields = []
    if not class_name:
        missing_fields.append("クラス")
    if not student_id.strip():
        missing_fields.append("学籍番号")
    if not nickname.strip():
        missing_fields.append("ニックネーム")

    unanswered = [q["id"] for q in QUESTIONS if not user_answers[q["id"]]]

    if missing_fields:
        st.error("がくせい じょうほう（くらす・がくせきばんごう・にっくねーむ）を すべて にゅうりょく してください。")
    elif unanswered:
        st.warning(f"まだ こたえていない もんだいが あります：{', '.join(unanswered)}")
    else:
        score = 0
        lines = [
            "==========================================",
            "第7回 確認テスト（回想法とコミュニケーション）提出結果",
            "==========================================",
            f"提出日時: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"クラス: {class_name}",
            f"学籍番号: {student_id.strip()}",
            f"ニックネーム: {nickname.strip()}",
            "",
        ]

        results_detail = []
        for q in QUESTIONS:
            u_ans = sorted(user_answers[q["id"]])
            c_ans = sorted(q["answer"])
            is_ok = u_ans == c_ans
            if is_ok:
                score += 10
            results_detail.append((q, u_ans, c_ans, is_ok))

            opt_map = {o["key"]: o["plain"] for o in q["options"]}
            chosen_texts = " / ".join(f"{k}:{opt_map[k]}" for k in u_ans)
            lines.append(f"[{q['id']}] {'○ 正解' if is_ok else '× 不正解'} | 選択: {', '.join(u_ans)} ({chosen_texts})")

        lines.insert(7, f"合計スコア: {score} / 100 点")
        lines.append("==========================================")
        report_text = "\n".join(lines)

        st.session_state["last_report_text"] = report_text
        st.session_state["last_score"] = score
        st.session_state["last_results"] = results_detail

if "last_report_text" in st.session_state:
    score = st.session_state["last_score"]
    report_text = st.session_state["last_report_text"]
    results_detail = st.session_state["last_results"]

    st.markdown(
        f"""
        <div class="guide-box">
            <h3 style="margin:0;">🎉 <ruby>採点<rt>さいてん</rt></ruby><ruby>結果<rt>けっか</rt></ruby>：{score} / 100 <ruby>点<rt>てん</rt></ruby></h3>
            <p style="margin:0.3rem 0 0 0;">
                <ruby>下<rt>した</rt></ruby>の<strong><ruby>方法<rt>ほうほう</rt></ruby>①</strong>または<strong><ruby>方法<rt>ほうほう</rt></ruby>②</strong>で、
                Google Classroom に<ruby>提出<rt>ていしゅつ</rt></ruby>してください。
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------------------------
    # 提出方法①：テキストをコピーして提出
    # --------------------------------------------------------------------------
    st.markdown(
        "#### 📋 <ruby>方法<rt>ほうほう</rt></ruby>①：テキストをコピーして<ruby>提出<rt>ていしゅつ</rt></ruby>する",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<p style='line-height:2.1;'>"
        "<ruby>右上<rt>みぎうえ</rt></ruby>の「📋 コピー」ボタンを<ruby>押<rt>お</rt></ruby>して、"
        "Google Classroom の<ruby>課題<rt>かだい</rt></ruby><ruby>画面<rt>がめん</rt></ruby>（コメントやドキュメント）に"
        "<ruby>貼<rt>は</rt></ruby>り<ruby>付<rt>つ</rt></ruby>けてください。"
        "</p>",
        unsafe_allow_html=True,
    )
    st.code(report_text, language=None)

    # --------------------------------------------------------------------------
    # 提出方法②：テキストファイルをデバイス内・Googleドライブに保存して提出
    # --------------------------------------------------------------------------
    st.markdown(
        "#### 💾 <ruby>方法<rt>ほうほう</rt></ruby>②：テキストファイル（.txt）を<ruby>保存<rt>ほぞん</rt></ruby>して<ruby>提出<rt>ていしゅつ</rt></ruby>する",
        unsafe_allow_html=True,
    )
    safe_id = re.sub(r"[^a-zA-Z0-9_-]", "", student_id.strip()) or "student"
    filename = f"session7_test_{safe_id}.txt"

    st.download_button(
        label="テキストファイル (.txt) を ダウンロード",
        data=report_text.encode("utf-8"),
        file_name=filename,
        mime="text/plain",
        use_container_width=True,
    )

    st.markdown(
        """
        <div class="guide-box" style="background-color:#eff6ff; border-color:#bfdbfe; border-left-color:#2563eb;">
            <strong>📱 <ruby>端末<rt>たんまつ</rt></ruby>（スマホ・PC）や Google ドライブへの<ruby>保存<rt>ほぞん</rt></ruby>・<ruby>提出<rt>ていしゅつ</rt></ruby><ruby>手順<rt>てじゅん</rt></ruby></strong>
            <ol style="margin-top:0.4rem; margin-bottom:0;">
                <li><ruby>上<rt>うえ</rt></ruby>のダウンロードボタンを<ruby>押<rt>お</rt></ruby>して、<code>.txt</code> ファイルを<ruby>端末<rt>たんまつ</rt></ruby>に<ruby>保存<rt>ほぞん</rt></ruby>します。</li>
                <li>Google ドライブに<ruby>保存<rt>ほぞん</rt></ruby>したい<ruby>場合<rt>ばあい</rt></ruby>は、<ruby>保存<rt>ほぞん</rt></ruby>したファイルから「<ruby>共有<rt>きょうゆう</rt></ruby>」→「ドライブに<ruby>保存<rt>ほぞん</rt></ruby>」を<ruby>選<rt>えら</rt></ruby>びます。</li>
                <li>Google Classroom の<ruby>課題<rt>かだい</rt></ruby>「＋<ruby>追加<rt>ついか</rt></ruby>または<ruby>作成<rt>さくせい</rt></ruby>」から「ファイル」または「Google ドライブ」を<ruby>選<rt>えら</rt></ruby>んで<ruby>添付<rt>てんぷ</rt></ruby>し、「<ruby>提出<rt>ていしゅつ</rt></ruby>」を<ruby>押<rt>お</rt></ruby>します。</li>
            </ol>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------------------------
    # 各問の解説（全漢字ルビ付き）
    # --------------------------------------------------------------------------
    with st.expander("📖 かいとう と かいせつ を みる"):
        for q, u_ans, c_ans, is_ok in results_detail:
            css_cls = "result-ok" if is_ok else "result-ng"
            mark = "⭕ <ruby>正解<rt>せいかい</rt></ruby>" if is_ok else "❌ <ruby>不正解<rt>ふせいかい</rt></ruby>"
            st.markdown(
                f"""
                <div class="{css_cls}">
                    <strong>{q['id']}：{mark}</strong>（あなたの<ruby>回答<rt>かいとう</rt></ruby>：{', '.join(u_ans)} ／ <ruby>正答<rt>せいとう</rt></ruby>：{', '.join(c_ans)}）<br>
                    {q['explanation_html']}
                </div>
                """,
                unsafe_allow_html=True,
            )
