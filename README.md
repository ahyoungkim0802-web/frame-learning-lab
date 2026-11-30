# Frame Learning Lab

학원 운영을 시스템으로 설계하는 교육 연구소 — 원페이지 사이트.

**Live:** https://ahyoungkim0802-web.github.io/frame-learning-lab/

## 파일

| 파일 | 내용 |
|---|---|
| `index.html` | 사이트 전체 (한 파일). 색·타이포는 상단 `:root` 변수에서 바꾼다 |
| `assets/card-front.png` | 대표 소개 섹션의 명함 앞면 이미지 |
| `og.png` | 카톡·SNS 공유 썸네일 1200×630 |
| `favicon.svg` | 더블 프레임 마크 파비콘 |
| `_build/` | 빌드 보조 스크립트 — QR 벡터 주입, OG 이미지·파비콘 생성, 미리보기 캡처. 사이트 동작과는 무관 |

## 고치기

- 문구는 `index.html` 안에서 직접 고친다.
- 색: `--stone #EEE8DC` / `--navy #1A2237` / `--ivory #FAF8F3`
- 서체: Cormorant Garamond(영문 세리프) · Pretendard(한글 본문) · Inter(라벨)
- 폰트는 CDN(Google Fonts, jsDelivr)에서 불러온다. 오프라인이면 시스템 폰트로 대체된다.

## 배포

`main` 브랜치 루트를 GitHub Pages가 그대로 서빙한다. 별도 빌드 단계 없음.
