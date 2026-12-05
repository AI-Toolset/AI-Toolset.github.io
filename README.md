# AI툴셋 통합 랜딩페이지 (링크허브)

`index.html` **단 하나의 파일**로 동작하는 무료 링크허브입니다. 외부 CDN·외부 폰트·외부 이미지 요청이 전혀 없어서(로고는 파일 안에 base64로 포함) 아래 어디든 폴더째 올리면 그대로 열립니다.

- GitHub Pages
- Netlify (드래그 & 드롭 배포)
- Cloudflare Pages
- 개인 웹호스팅 / Notion 임베드용 호스팅

## 파일 구성

| 경로 | 설명 |
| --- | --- |
| `index.html` | 실제 배포 파일 (자체 완결형, 약 100KB) |
| `README.md` | 이 문서 |
| `_src/template.html` | 편집용 원본 (로고 자리표시자 포함) |
| `_src/assets/wolf-192.png`, `wolf-96.png` | 파비콘·프로필용 늑대 로고 |
| `_src/build.py` | 원본 → `index.html` 빌드 스크립트 |

> 배포할 때는 `index.html`만 있으면 됩니다. 수정은 `_src/template.html`을 고친 뒤 `python3 _src/build.py`로 다시 빌드하세요. (`index.html`을 직접 고쳐도 되지만, 그러면 다음 빌드에서 덮어써집니다.)

## 포함된 링크 7개

1. 무료 노션 점검표 (사회초년생 월급·숨은 구독비 1분 점검표)
2. 크몽 디지털 템플릿 (`@Rickey`)
3. 네이버 블로그 `일상세상` (`blog.naver.com/can8400`)
4. 유튜브 `AI툴셋`
5. 틱톡 `@aitoolset.kr`
6. 인스타그램 `@aitoolset.kr`
7. 네이버 클립 `@aitoolset`

## 기능

- 다크/라이트 테마: 기기 설정을 따라가고, 우측 상단 버튼으로 바꾸면 브라우저에 기억됩니다.
- 모바일 세로 화면 기준으로 설계하고, 태블릿·PC에서는 가운데 520px 컬럼으로 표시됩니다.
- 모든 링크는 새 탭에서 열리며 `rel="noopener noreferrer"`가 걸려 있습니다.
- 자바스크립트가 꺼져 있어도 내용과 링크는 그대로 보입니다(다크 테마 고정).

## 배포 예시 (GitHub Pages)

```bash
# 저장소 루트에 index.html 을 두고 올린 뒤
# Settings → Pages → Source: Deploy from a branch → main / (root)
```
