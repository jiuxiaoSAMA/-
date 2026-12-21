import base64
from collections import Counter
from pathlib import Path

import streamlit as st


st.set_page_config(
    page_title="东方造境 · 国风数字艺术展",
    page_icon="✦",
    layout="wide",
)

IMAGE_DIR = Path(__file__).parent / "images"

# 展品数据统一放在列表和字典中。增加作品时，只需再添加一条字典记录。
ARTWORKS = [
    {
        "id": "01",
        "title": "山海来信",
        "category": "数字插画",
        "tool": "Procreate",
        "author": "林间造物",
        "image": "mountain_letter.svg",
        "description": "云海翻涌之间，一只白鹤衔着远方的信，越过层峦，落在春日的山巅。画面以青绿山水为底色，想象人与自然之间一封迟到的回信。",
    },
    {
        "id": "02",
        "title": "月下游园",
        "category": "数字插画",
        "tool": "Photoshop",
        "author": "阿禾",
        "image": "moon_garden.svg",
        "description": "月光照亮园林的一角，花窗外的树影像一首没有写完的诗。作品把传统园林的借景与留白放进数字画布，希望观众愿意在这里多停留一会儿。",
    },
    {
        "id": "03",
        "title": "青瓷回响",
        "category": "三维渲染",
        "tool": "Blender",
        "author": "青白工作室",
        "image": "celadon_echo.svg",
        "description": "一只青瓷瓶在水面上投下安静的倒影。釉色由浅青渐入深蓝，细小的开片纹理记录火与土相遇的痕迹。",
    },
    {
        "id": "04",
        "title": "云纹之间",
        "category": "三维渲染",
        "tool": "Blender",
        "author": "木石",
        "image": "cloud_pattern.svg",
        "description": "把古建筑屋檐上的卷云纹拆解成可游走的空间。层叠的金色线条忽远忽近，像从一座想象中的宫殿里缓缓升起。",
    },
    {
        "id": "05",
        "title": "灯火入长安",
        "category": "动态视觉",
        "tool": "After Effects",
        "author": "一帧东方",
        "image": "lantern_city.svg",
        "description": "入夜后，灯笼一盏接一盏亮起，暖色光点沿着街巷流动。画面定格在灯火最盛的瞬间，邀请观众想象下一帧会发生什么。",
    },
    {
        "id": "06",
        "title": "潮生",
        "category": "动态视觉",
        "tool": "Processing",
        "author": "潮汐实验室",
        "image": "tide_rhythm.svg",
        "description": "青蓝色的波纹一圈圈向外扩散，像潮水，也像一声落入水面的问候。重复与变化交替出现，让静止的画面有了呼吸感。",
    },
    {
        "id": "07",
        "title": "灵兽集",
        "category": "AI创意",
        "tool": "AI绘图 + 手工修图",
        "author": "小满",
        "image": "spirit_beast.svg",
        "description": "从山海经中的异兽获得灵感，尝试让鹿角、鱼鳞与云气在同一个形象里共存。生成图像只是起点，最后的构图和配色由作者重新整理。",
    },
    {
        "id": "08",
        "title": "纸上星河",
        "category": "AI创意",
        "tool": "AI绘图 + 数字合成",
        "author": "折光",
        "image": "paper_galaxy.svg",
        "description": "一张旧纸被折成小小的山峦，星光从折痕间流出。作品把熟悉的纸艺与遥远的宇宙并置，想象手边的一页也能通向万里之外。",
    },
]

CATEGORIES = list(dict.fromkeys(item["category"] for item in ARTWORKS))

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;500;600;700&display=swap');

    .stApp {
        background:
            radial-gradient(ellipse at 82% 4%, rgba(196, 143, 92, .09), transparent 32%),
            #f7f4ed;
        color: #292b28;
    }
    .block-container { max-width: 1180px; padding-top: 2rem; }
    h1, h2, h3, .serif { font-family: 'Noto Serif SC', Georgia, serif; }
    .hero {
        position: relative; overflow: hidden; min-height: 340px;
        padding: 3.5rem 4rem; border-radius: 20px;
        background: linear-gradient(112deg, #162e2b 0%, #27413a 58%, #50604b 100%);
        color: #f7f2e7; display: flex; flex-direction: column; justify-content: center;
        box-shadow: 0 18px 50px rgba(32, 48, 41, .12);
    }
    .hero:after {
        content: ""; position: absolute; width: 360px; height: 360px; border-radius: 50%;
        border: 1px solid rgba(239, 213, 160, .24); right: 7%; top: -40px;
        box-shadow: 0 0 0 28px rgba(239, 213, 160, .035),
                    0 0 0 58px rgba(239, 213, 160, .025);
    }
    .hero-kicker { color: #d7bd88; letter-spacing: .28em; font-size: .82rem; }
    .hero h1 { color: #fffaf0; font-size: clamp(2.5rem, 6vw, 4.2rem); margin: .8rem 0; }
    .hero-copy { max-width: 540px; color: #e4e0d5; line-height: 1.9; font-size: 1.02rem; }
    .section-label {
        color: #a56d43; font-size: .78rem; letter-spacing: .22em;
        text-transform: uppercase; margin-bottom: .35rem;
    }
    .section-title { font-size: 1.75rem; margin: 0 0 .4rem; color: #263630; }
    .section-copy { color: #77766d; line-height: 1.8; margin-bottom: 1rem; }
    .art-card {
        background: #fffdf8; border: 1px solid #e8e2d6; border-radius: 14px;
        padding: 12px 12px 8px; margin-bottom: 4px;
        box-shadow: 0 5px 18px rgba(50, 46, 37, .045);
    }
    .art-card img { display: block; width: 100%; aspect-ratio: 1.52; object-fit: cover; border-radius: 9px; }
    .art-title { font-family: 'Noto Serif SC', Georgia, serif; color: #263630; font-size: 1.15rem; margin-top: 12px; }
    .art-meta { color: #887e6d; font-size: .84rem; margin-top: 4px; }
    .detail-box {
        background: #fffdf8; border: 1px solid #e8e2d6; border-radius: 16px;
        padding: 1.4rem; box-shadow: 0 8px 26px rgba(50, 46, 37, .06);
    }
    .closing {
        border-top: 1px solid #ddd6c9; margin-top: 2rem; padding: 1.5rem 0 1rem;
        color: #77766d; line-height: 1.9;
    }
    [data-testid="stMetric"] {
        background: #fffdf8; padding: 16px 18px; border: 1px solid #e8e2d6;
        border-radius: 12px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <section class="hero">
      <div class="hero-kicker">DIGITAL ART EXHIBITION · 2026</div>
      <h1>东方造境</h1>
      <div class="hero-copy">
        一场关于传统意象与数字想象的相遇。沿着山水、器物、光影与灵感的线索，
        慢慢走进一个由年轻创作者共同搭建的东方世界。
      </div>
    </section>
    """,
    unsafe_allow_html=True,
)

st.write("")
st.markdown(
    """
    <div class="section-label">序厅 · PROLOGUE</div>
    <div class="section-title">从一笔一画，走进数字山海</div>
    <div class="section-copy">
      这不是一册作品集，而是一段小小的观看旅程。我们把熟悉的东方纹样、山水与传说，
      放进新的画布和工具里；请先选择一个展区，也可以搜索作品名称，再点开作品细看。
    </div>
    """,
    unsafe_allow_html=True,
)

filter_col, search_col = st.columns([1, 2])
with filter_col:
    selected_category = st.selectbox("选择展区", ["全部"] + CATEGORIES)
with search_col:
    search_term = st.text_input("搜索作品", placeholder="试试输入：山、月、灯……")

# 用条件判断按类别和关键词筛选，所有卡片都由下面的循环生成。
visible_artworks = [
    item
    for item in ARTWORKS
    if (selected_category == "全部" or item["category"] == selected_category)
    and (search_term.strip().casefold() in item["title"].casefold())
]

if not visible_artworks:
    st.info("没有找到符合条件的作品，请换个关键词或展区试试。")

for start in range(0, len(visible_artworks), 3):
    columns = st.columns(3, gap="large")
    for column, artwork in zip(columns, visible_artworks[start : start + 3]):
        image_bytes = (IMAGE_DIR / artwork["image"]).read_bytes()
        image_uri = base64.b64encode(image_bytes).decode("ascii")
        with column:
            st.markdown(
                f"""
                <div class="art-card">
                  <img src="data:image/svg+xml;base64,{image_uri}" alt="{artwork['title']}">
                  <div class="art-title">{artwork['title']}</div>
                  <div class="art-meta">{artwork['category']}　·　作品 {artwork['id']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("查看作品详情", key=f"detail_{artwork['id']}", use_container_width=True):
                st.session_state["selected_artwork_id"] = artwork["id"]

visible_ids = {item["id"] for item in visible_artworks}
if st.session_state.get("selected_artwork_id") not in visible_ids:
    st.session_state["selected_artwork_id"] = None

selected_artwork = next(
    (
        item
        for item in visible_artworks
        if item["id"] == st.session_state.get("selected_artwork_id")
    ),
    None,
)

if selected_artwork:
    st.write("")
    st.markdown(
        '<div class="section-label">驻足 · TAKE A CLOSER LOOK</div>'
        '<div class="section-title">作品详情</div>',
        unsafe_allow_html=True,
    )
    detail_image = base64.b64encode(
        (IMAGE_DIR / selected_artwork["image"]).read_bytes()
    ).decode("ascii")
    image_col, text_col = st.columns([1.15, 1])
    with image_col:
        st.markdown(
            f'<div class="detail-box"><img style="width:100%;border-radius:10px" '
            f'src="data:image/svg+xml;base64,{detail_image}" alt="{selected_artwork["title"]}"></div>',
            unsafe_allow_html=True,
        )
    with text_col:
        st.markdown(
            f"""
            <div class="detail-box">
              <div class="section-label">{selected_artwork['category']} · 作品 {selected_artwork['id']}</div>
              <h2 class="serif">{selected_artwork['title']}</h2>
              <p><b>创作工具</b>　{selected_artwork['tool']}</p>
              <p><b>作者</b>　{selected_artwork['author']}</p>
              <p style="line-height:1.9;color:#625f56">{selected_artwork['description']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    if st.button("关闭详情，返回展品", key="close_detail"):
        st.session_state["selected_artwork_id"] = None
        st.rerun()

st.write("")
st.markdown(
    """
    <div class="section-label">展区 · THE COLLECTION</div>
    <div class="section-title">让不同的想象彼此照面</div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="closing">
      <b class="serif">结语</b><br>
      谢谢你在这里停留。传统并不只在远方，也可以在新的工具里生长；
      愿每一件作品，都是通往下一段想象的小小入口。
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-label">数据手记 · GALLERY NOTES</div>'
    '<div class="section-title">本次展览的数据</div>',
    unsafe_allow_html=True,
)

filtered_counts = Counter(item["category"] for item in visible_artworks)
total_col, shown_col, category_col = st.columns(3)
total_col.metric("展品总数", len(ARTWORKS))
shown_col.metric("当前显示", len(visible_artworks))
category_col.metric("展览类别", len(CATEGORIES))

chart_data = {
    "类别": CATEGORIES,
    "展品数量": [filtered_counts[category] for category in CATEGORIES],
}
st.bar_chart(chart_data, x="类别", y="展品数量", height=280)
st.caption("类别统计会随上方的展区筛选和关键词搜索实时更新。")
