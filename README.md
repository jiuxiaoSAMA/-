# 东方造境 · 国风数字艺术展

一个使用 Python 和 Streamlit 制作的交互式数字艺术展厅。展品信息保存在 `app.py` 的字典列表中，展品图片统一放在 `images/` 目录。

## 运行

需要 Python 3.9–3.11。

```powershell
cd digital_art_gallery
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

浏览器打开 Streamlit 显示的本地地址即可体验。

## 项目结构

```text
digital_art_gallery/
├── app.py
├── requirements.txt
├── README.md
├── development_log.md
└── images/
    ├── cloud_pattern.svg
    ├── celadon_echo.svg
    ├── lantern_city.svg
    ├── mountain_letter.svg
    ├── moon_garden.svg
    ├── paper_galaxy.svg
    ├── spirit_beast.svg
    └── tide_rhythm.svg
```

## 页面功能

- 封面、策展导言、序厅、展区、结语。
- 8 件原创示意展品，分为 4 个类别。
- 按类别筛选，并按名称关键词搜索。
- 点击卡片下方的按钮查看大图、类别、工具、作者和创作说明；可以关闭详情。
- 展示展品总数、当前显示数量和类别数量；柱状图随筛选条件更新。

添加作品时，在 `app.py` 的 `ARTWORKS` 列表添加一条字典，并将对应图片放入 `images/`。当前图片是项目内绘制的 SVG 示意图，方便直接运行；正式展映前可替换为自己创作或有权使用的作品图片。

## AI 协作说明

本项目的代码由 AI 辅助生成，是可继续修改的起点。请先运行并阅读数据列表、筛选条件、循环渲染和统计代码，再替换为自己的主题与作品，并在提交前按课堂要求核对和完善开发记录。

当前版本是本地演示项目，尚未部署为公开网址；如需提交线上网址，需要再部署到学校允许使用的平台。
