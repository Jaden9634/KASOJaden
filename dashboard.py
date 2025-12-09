import streamlit as st
import requests
from bs4 import BeautifulSoup
import pandas as pd

st.title("🔍 Jaden 매체 안전이슈 모니터링 Proto타입 (카페/블로그/뉴스만)")

keyword = st.text_input("검색어", "글로벌고객안전분석팀")

if st.button("검색"):
    headers = {"User-Agent": "Mozilla/5.0"}
    url = f"https://search.naver.com/search.naver?query={keyword}"
    resp = requests.get(url, headers=headers)
    soup = BeautifulSoup(resp.text, "html.parser")

    titles = []
    links = []

    # 네이버 통합검색에서 결과 링크(a 태그) 추출
    for a in soup.find_all("a", href=True):
        href = a["href"]
        text = a.get_text().strip()

        # 1) 카페/블로그/뉴스 도메인만 필터
        is_cafe = "cafe.naver.com" in href
        is_blog = "blog.naver.com" in href
        is_news = "news.naver.com" in href

        if not (is_cafe or is_blog or is_news):
            continue

        # 2) 제목이 너무 짧은 네이버 UI 텍스트 제거
        if len(text) < 5:
            continue

        titles.append(text)
        links.append(href)

    if titles:
        df = pd.DataFrame(
            {
                "제목": titles[:10],
                "링크": links[:10],
            }
        )

        st.success(f"✅ {len(df)}건 검색됨! (카페/블로그/뉴스만)")
        # 링크 컬럼을 클릭 가능하게 표시
        st.dataframe(
            df,
            column_config={
                "링크": st.column_config.LinkColumn("원문 링크"),
            },
            use_container_width=True,
        )
    else:
        st.warning("카페/블로그/뉴스 검색 결과가 없습니다. 다른 키워드로 시도해 보세요.")