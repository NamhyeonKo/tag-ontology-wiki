# 사용 및 워크플로 가이드

이 가이드는 Claude Code, Codex, Google Antigravity에서 **TOW(Tag Ontology for Wiki)**를 활용하는 일상적인 워크플로를 안내합니다.

설치 및 호스트 설정은 [설치 가이드](installation.md)를, 12개 스킬 전체 목록과 헬퍼 명령은 [레퍼런스](reference.md)를 참고하세요. 스킬이 실행 시 직접 읽는 규약 문서는 [방법론](../methodology.md), [내용 보존](../preservation.md), [사후 관리](../post-curation.md)에서 확인할 수 있습니다.

## 1. 호스트별 스킬 호출 방법

지원하는 세 에이전트 호스트는 모두 같은 12개 스킬과 규약을 공유합니다:

| 호스트 | 호출 예시 |
| --- | --- |
| **Claude Code** | `/tow:tow-query` |
| **Codex** | `$` 또는 `/skills`에서 `tow-query` 선택 |
| **Google Antigravity** | `/tow-query` |

## 2. 볼트 또는 프로젝트 설정 (`tow-setup`)

- **볼트 단독 워크플로:** Obsidian 볼트를 워크스페이스로 열고 `tow-setup`을 실행하세요. TOW는 Obsidian Sync로 동기화할 수 있도록 볼트 설정을 보이는 `tow/` 폴더(`tow/config.json`, `tow/tag-dictionary.json`)에 저장합니다. PARA 폴더를 채택하거나 기존 폴더 구조를 그대로 유지할 수 있습니다.
- **프로젝트 + 연결된 볼트 워크플로:** 코딩 프로젝트를 워크스페이스로 열고 `tow-setup`을 실행해 개인 볼트를 연결하고(`$TOW_VAULT` 또는 `~/.tow/config.json`에 저장하며 Git 추적 프로젝트 파일에는 절대 기록하지 않음) 필요에 따라 `.tow/` 프로젝트 메타데이터를 초기화하세요.

## 3. 볼트 및 프로젝트 노트 검색 (`tow-query`)

`tow-query`는 엄격하게 읽기 전용으로 동작합니다. 태그 사전의 개념(하위 개념 롤업과 `AND` / `OR` / `NOT` 포함), 제목, 제목줄(heading), 본문 텍스트, frontmatter 속성을 결합한 단일 `tow search` 쿼리를 실행한 뒤, 답변에 필요한 일치 노트만 엽니다:

```text
개념이나 카테고리로 RAG 관련 프로젝트 노트를 찾아 줘. 대체된 문서는 제외하고,
현재 프로젝트와 연결된 볼트를 모두 검색한 뒤 요약 전에 일치한 노트를 읽고
출처, 경로, 일치 이유를 알려 줘.
```

## 4. 태깅, 사전 동기화 및 내용 보존

- **태그 추천 (`tow-tag-suggest`):** 볼트 노트나 프로젝트 문서(원본 프로젝트 파일을 수정하지 않고 `.tow/` 오버레이에 저장)에 어울리는 개념 태그를 추천합니다. 사용자가 선택한 태그만 적용합니다.
- **사전 동기화 (`tow-tag-sync`):** 새 태그, 별칭, 계층 변경 사항을 `tow/tag-dictionary.json`과 맞추거나, 승인 후 프로젝트 개념을 볼트 사전으로 가져옵니다.
- **서식 및 lint 검사 (`tow-check`):** frontmatter, Markdown, 수식, 코드 펜스, 표, 참조를 점검합니다. 먼저 결과를 보고하며, 선택적 수정 시 `tow verify-body`로 검증해 본문 문장, 수식·코드 내용, 표 값을 보존합니다.
- **프로젝트 노트를 볼트로 전송 (`tow-send-vault`):** 명시적 승인을 거친 뒤 선택한 프로젝트 내용으로 새 볼트 노트를 생성합니다.

## 5. 선택적 사후 관리 워크플로

`tow-edit`, `tow-merge`, `tow-ingest`, `tow-review`는 사용자가 지정한 템플릿과 건별 명시적 선택에 따라 동작하는 선택형 워크플로입니다. 기본적으로 캡처 정리와 병합은 문장을 다시 쓰거나 버리지 않고 원문을 그대로 옮깁니다. 정확한 경계는 [사후 관리](../post-curation.md)와 [내용 보존](../preservation.md)을 참고하세요.
