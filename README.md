# AI 스킬팩

교사용 AI 설치 묶음. 플러그인 5종과 추천 도구를 Claude와 ChatGPT Codex에 설치한다.

안내 사이트: https://ai-skillpack.vercel.app

## 채팅창에 붙여넣어 설치

### Claude (Claude 앱 Code 탭) · Windows

```text
AI 스킬팩을 설치해줘. 아래 명령을 한 글자도 바꾸지 말고 그대로 실행해줘. 5~10분 걸리니 시간 제한에 걸리지 않게 백그라운드로 실행하고 끝날 때까지 기다려줘. 끝나면 설치된 것과 실패한 것을 짧게 알려줘.
powershell -NoProfile -Command "irm https://ai-skillpack.vercel.app/claude.ps1 | iex"
```

### Claude (Claude 앱 Code 탭) · macOS

```text
AI 스킬팩을 설치해줘. 아래 명령을 한 글자도 바꾸지 말고 그대로 실행해줘. 5~10분 걸리니 시간 제한에 걸리지 않게 백그라운드로 실행하고 끝날 때까지 기다려줘. 끝나면 설치된 것과 실패한 것을 짧게 알려줘.
curl -fsSL https://ai-skillpack.vercel.app/claude.sh | sh
```

### ChatGPT Codex · Windows

```text
AI 스킬팩을 설치해줘. 아래 명령을 한 글자도 바꾸지 말고 그대로 실행해줘. 5~10분 걸리니 시간 제한에 걸리지 않게 백그라운드로 실행하고 끝날 때까지 기다려줘. 끝나면 설치된 것과 실패한 것을 짧게 알려줘.
powershell -NoProfile -Command "irm https://ai-skillpack.vercel.app/codex.ps1 | iex"
```

### ChatGPT Codex · macOS

```text
AI 스킬팩을 설치해줘. 아래 명령을 한 글자도 바꾸지 말고 그대로 실행해줘. 5~10분 걸리니 시간 제한에 걸리지 않게 백그라운드로 실행하고 끝날 때까지 기다려줘. 끝나면 설치된 것과 실패한 것을 짧게 알려줘.
curl -fsSL https://ai-skillpack.vercel.app/codex.sh | sh
```

## 명령 없이 Claude 앱 메뉴로

사용자 지정 → 플러그인 → 추가 → 마켓플레이스 추가 → `jnsssoll/ai-skillpack`

## 지우기

### Windows

```text
AI 스킬팩을 지워줘. 아래 명령을 한 글자도 바꾸지 말고 그대로 실행하고, 지운 것과 그대로 둔 것을 짧게 알려줘.
powershell -NoProfile -Command "irm https://ai-skillpack.vercel.app/uninstall.ps1 | iex"
```

### macOS

```text
AI 스킬팩을 지워줘. 아래 명령을 한 글자도 바꾸지 말고 그대로 실행하고, 지운 것과 그대로 둔 것을 짧게 알려줘.
curl -fsSL https://ai-skillpack.vercel.app/uninstall.sh | sh
```

## 고치고 다시 만들기

원본은 `src/plugins/`, `install.sh`, `install.ps1`, `catalog/`, `site/template.html`, `site/live-html/`이다.
`plugins/`, `.claude-plugin/`, `.agents/`, `public/`, `vercel.json`은 빌드 결과이므로 직접 고치지 않는다.

```text
python tools/make_site.py
python tools/check.py
python tests/guard_test.py
```

설치 주소나 저장소를 바꾸려면 `python tools/rename_site.py 새주소 계정/저장소` 를 실행한 뒤 다시 빌드한다.

## 출처·라이선스

공개 자료를 고쳐 만들었다. 원저작자와 수정 사항은 [NOTICE](NOTICE), 이용 조건은 [LICENSE](LICENSE)를 본다.
코드 MIT · 문서 CC BY 4.0.
