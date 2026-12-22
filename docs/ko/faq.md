# 자주 묻는 질문 (FAQ)

## TOW를 사용하려면 PARA 폴더나 frontmatter를 반드시 써야 하나요?

아니요. PARA 폴더(`Projects`, `Areas`, `Resources`, `Archives`), 분류 필드(`category`, `type`, `status`, `kind`), 개념 태그 온톨로지는 각각 독립적으로 선택할 수 있는 세 개의 계층입니다. `tow-query`는 frontmatter가 전혀 없는 노트를 포함해 기존 볼트 구조 그대로에서 동작합니다.

## TOW가 내 노트를 자동으로 다시 쓰거나 요약하거나 재구성하나요?

아니요. 일반 유지 관리 워크플로(`tow-check`, `tow-tag-suggest`, `tow-tag-sync`, `tow-classify`, `tow-link`)는 문장, 수식·코드 내용, 표 값을 그대로 보존하며 스냅샷과 `tow verify-body`로 이를 검증합니다. 선택적 사후 관리 스킬(`tow-edit`, `tow-merge`, `tow-ingest`, `tow-review`)도 기본적으로 원문을 그대로 옮기며, 사용자가 명시적으로 선택한 경우와 지정한 템플릿 아래에서만 내용을 수정하거나 폐기합니다. 자세한 내용은 [내용 보존](../preservation.md)과 [사후 관리](../post-curation.md)를 참고하세요.

## TOW가 내 볼트를 외부 호스팅 서버로 전송하나요?

아니요. TOW에는 호스팅 백엔드가 없습니다. 모든 작업은 선택한 에이전트 호스트(Claude Code, Codex, Antigravity)를 통해 로컬에서 실행되며, 호스트가 파일 권한을 제어하고 요청 범위 안에서 열린 노트만 처리합니다.

## 왜 볼트 파일은 `tow/`에, 프로젝트 파일은 `.tow/`에 저장하나요?

Obsidian Sync는 `.obsidian` 이외의 숨김 점(`.`) 폴더를 동기화하지 않으므로 볼트 쪽 TOW 파일은 보이는 `tow/` 폴더에 둡니다. 반면 코드 저장소에서는 프로젝트 파일을 방해하지 않고 원본 문서를 수정하지 않은 채 유지하기 위해 `.tow/`를 사용합니다.

## `tow lint`와 `tow-check`의 차이는 무엇인가요?

`tow lint`는 채택한 TOW 분류 필드와 태그 개수를 확인하는 결정론적 헬퍼 검사입니다. `tow-check` 스킬은 `lint` 실행에 더해 노트별로 Markdown, 수식, 코드 펜스, 표, 참조를 검토합니다.

## Obsidian 플러그인 및 VS Code 확장과 함께 사용할 수 있나요?

네. 그것이 바로 Tag Ontology 생태계의 핵심 설계입니다. 세 도구 모두 정확히 같은 `tow/tag-dictionary.json`과 `.tow/tag-dictionary.json` 파일을 읽고 관리합니다.
