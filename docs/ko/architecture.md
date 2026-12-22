# 아키텍처

**TOW(`tag-ontology-wiki`)**는 호스트 독립적인 에이전트 스킬, 정규 런타임 정책 문서, 의존성 없는 Python 헬퍼, 그리고 결정론적 `tag-ontology` npm CLI를 결합한 구조입니다.

## 계층별 실행 흐름

```text
Agent Host (Claude Code · Codex · Google Antigravity)
  │  loads plugin manifest (.claude-plugin/ · .agents/plugins/ · plugin.json)
  ▼
skills/<skill>/SKILL.md
  │  reads canonical runtime contracts directly from docs/:
  │  • docs/methodology.md   (scope, tow search, helper path resolution)
  │  • docs/recipe.md        (optional PARA / classification / ontology recipe)
  │  • docs/preservation.md  (snapshot + verify-body contract)
  │  • docs/post-curation.md (opt-in aftercare boundaries)
  ▼
scripts/tow.py  (Python 3.10+ stdlib only)
  │  • vault & project scope resolution (tow/ vs .tow/ vs ~/.tow/config.json)
  │  • unified `tow search` (concepts + titles + headings + text + properties)
  │  • byte-exact `verify-body` snapshot verification
  │  • classification lint & starter templates
  ▼  npx --yes tag-ontology@0.3.2 … --json
tag-ontology CLI
  │  deterministic note parsing, hierarchy roll-up, dictionary validation & plan/apply
  ▼
Obsidian Vault (tow/)  +  Coding Project (.tow/, source files untouched)
```

## 핵심 아키텍처 특성

1. **결정론적 코어와 모델 판단의 분리:** LLM은 사용자 의도를 해석하고 후보 개념을 선택하며 결과를 설명합니다. 결정론적 코드(`scripts/tow.py` + `tag-ontology` CLI)는 계층 롤업, 불리언 `AND`/`OR`/`NOT` 매칭, 바이트 단위 본문 검증을 실행합니다.
2. **코드로서의 런타임 문서:** `docs/methodology.md`, `docs/recipe.md`, `docs/preservation.md`, `docs/post-curation.md`는 스킬이 실행 시 직접 읽는 문서입니다. `docs/` 바로 아래에 경로를 안정적으로 유지하는지 `tests/test_packaging.py`가 검증합니다.
3. **한 번의 검색, 최소한의 열기:** `tow-query`는 볼트와 프로젝트 범위에 걸쳐 `tow search`를 단 한 번 실행하고 답변에 필요한 일치 노트만 열어 전체 볼트 스캔이나 임베딩 파이프라인을 피합니다.
4. **서드파티 Python 런타임 의존성 없음:** `scripts/tow.py`는 Python 3.10 이상 표준 라이브러리만 사용하므로 별도 가상 환경 없이 macOS, Linux, Windows 호스트에서 즉시 실행됩니다.

로컬 테스트와 기여자 규칙은 [개발 가이드](development.md)와 [평가](../evaluation.md)를 참고하세요.
