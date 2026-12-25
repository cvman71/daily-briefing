# Daily Briefing (GitHub Actions + GitHub Pages)

매일 아침 한국시간(KST) 기준으로 경제·정치 주요 뉴스 TOP 10과 관심·주목 종목 5개를 수집해 `data/briefing.json`과 `index.html`을 자동 생성하고, GitHub Pages로 배포하는 파이프라인입니다.

## 주요 기능
- **자동 일일 갱신:** GitHub Actions 스케줄(`cron: "30 22 * * *"` → KST 07:30) 및 수동 실행(`workflow_dispatch`) 지원
- **데이터·화면 분리:** 수집 스냅샷(`data/briefing.json`)과 렌더링 템플릿(`templates/index.template.html`)을 거쳐 `index.html` 생성
- **폴백(Fallback) 보호:** 외부 RSS 수집 실패 또는 빈 응답 시 이전 `data/briefing.json`을 유지해 배포 깨짐 방지
- **UI 필터링:** 다크/라이트 테마 전환, 뉴스 카테고리 필터, 시장(미국/국내) 필터, 인쇄 스타일 지원

## 저장소 구조
```text
daily-briefing/
├── .github/
│   └── workflows/
│       └── update_briefing.yml
├── scripts/
│   └── build_briefing.py
├── templates/
│   └── index.template.html
├── data/
│   └── briefing.json          # 첫 실행 이후 자동 생성
└── index.html                 # GitHub Pages 배포 대상 (자동 생성)