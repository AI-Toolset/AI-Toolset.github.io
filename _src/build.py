#!/usr/bin/env python3
"""AI툴셋 랜딩페이지 빌드 스크립트

_src/template.html 의 __AVATAR_B64__ / __FAVICON_B64__ 자리표시자에
_src/assets 의 늑대 로고 PNG를 base64 data URI로 넣어
drafts/aitoolset-landing/index.html (단일 파일, 외부 요청 0) 을 만든다.

사용법:  python3 _src/build.py
"""
from __future__ import annotations

import base64
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_src"

template = (SRC / "template.html").read_text(encoding="utf-8")
avatar = base64.b64encode((SRC / "assets" / "wolf-192.png").read_bytes()).decode()
favicon = base64.b64encode((SRC / "assets" / "wolf-96.png").read_bytes()).decode()

html = template.replace("__AVATAR_B64__", avatar).replace("__FAVICON_B64__", favicon)
if "__AVATAR_B64__" in html or "__FAVICON_B64__" in html:
    raise SystemExit("치환되지 않은 자리표시자가 있습니다.")

out = ROOT / "index.html"
out.write_text(html, encoding="utf-8")
print(f"built {out.relative_to(ROOT.parent.parent)} ({len(html.encode()):,} bytes)")
