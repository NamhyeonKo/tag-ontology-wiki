# GitHub에서 TOW 설치 및 사용하기

[개요](../../README.md) · [기여하기](../../CONTRIBUTING.md)

TOW는 Claude Code, Codex, Google Antigravity에 열두 개의 스킬을 추가합니다. 볼트 유지 관리 스킬은 Obsidian 볼트 안에서 동작하며, `tow-query`, 프로젝트 태깅, `tow-send-vault`는 개인 볼트에 연결된 별도의 프로젝트 워크스페이스도 지원합니다. 이 공개 저장소에서 바로 설치할 수 있으며, 공식 디렉터리 등록은 필요하지 않습니다.

## 호스트에 설치하기

호스트에서 Git과 Python 3.10 이상을 사용할 수 있어야 합니다. 선택 기능인 `tag-ontology` 파싱·온톨로지 기능을 사용하려면 Node.js 22.18 이상과 npm/npx가 필요합니다. 파일 검색이나 본문 작업은 없이도 실행할 수 있습니다. CLI를 처음 실행할 때 npm에서 `tag-ontology@0.3.2`를 내려받을 수 있습니다. TOW는 호스트의 모델, 계정, 파일 권한 및 개인정보 설정을 그대로 사용하며 별도의 서비스나 API 키가 필요하지 않습니다.

**Claude Code — Claude Code 세션 안에서 실행하세요:**

```text
/plugin install tow --marketplace tag-ontology/tag-ontology-wiki
```

Claude Code 2.1.275 미만 버전에서는 아래 두 명령을 대신 사용하세요:

```text
/plugin marketplace add tag-ontology/tag-ontology-wiki
/plugin install tow@tag-ontology-wiki
```

**Codex — 터미널에서 실행하세요:**

```bash
codex plugin marketplace add tag-ontology/tag-ontology-wiki --ref main
codex plugin add tow@tag-ontology-wiki --json
```

**Antigravity — 터미널에서 실행하세요:**

```bash
agy plugin install https://github.com/tag-ontology/tag-ontology-wiki
```

설치 후 새 호스트 세션을 시작하세요. 볼트 유지 관리를 하려면 Obsidian 볼트를 워크스페이스로 엽니다. 크로스 프로젝트 작업을 하려면 프로젝트를 워크스페이스로 열고 아래 안내에 따라 볼트를 연결하세요. TOW는 개인 볼트 경로를 프로젝트 메타데이터에 저장하지 않습니다. TOW의 보장 범위는 자체 워크플로와 명령에 한정되며 임의의 셸 명령에는 적용되지 않습니다. 셸은 파일 도구 규칙을 우회할 수 있으므로, 프로세스 수준의 강제 경계는 호스트 샌드박싱이나 OS 권한이 담당합니다.

## 플러그인 로드 확인

터미널에서 해당 호스트의 명령을 실행하세요:

| 호스트 | 설치 상태 확인 | 새 세션에서 스킬 선택 |
| --- | --- | --- |
| Claude Code | `claude plugin details tow@tag-ontology-wiki` | `/tow:tow-query` |
| Codex | `codex plugin list --json` | `$` 또는 `/skills`에서 `tow-query` 선택 |
| Antigravity | `agy plugin list --json` | `/tow-query` |

표시되는 항목에서 `tow`, 버전 `0.6.0`, 활성화 상태를 확인하세요. 새 세션의 스킬 선택기에서 `tow-query`, `tow-send-vault`, `tow-check`, `tow-tag-suggest`, `tow-tag-sync`와 함께 `tow-classify`, `tow-link`, `tow-edit`, `tow-merge`, `tow-review`, `tow-ingest`, `tow-setup`까지 총 열두 개의 스킬이 보이는지 확인합니다. Claude의 `plugin details`는 구성 요소를 나열하며, `claude plugin list --json`에서도 설치 경로와 활성화 상태를 확인할 수 있습니다. Codex의 설치 결과는 `installedPath`를 반환하며, 플러그인 목록은 스킬 목록이 아닙니다. Antigravity의 목록은 `path`와 검색된 스킬 목록을 함께 보여 줍니다.

## 볼트 설정하기

TOW 0.6.0은 `"kind": "vault"`가 포함된 `<vault>/tow/config.json`을 읽습니다. 기존 `<vault>/.tow/config.json` 및 레거시 볼트도 마이그레이션하기 전까지 계속 읽을 수 있습니다. 설정 파일이 없을 때 적용되는 레거시 호환 기본값은 다음과 같습니다:

```json
{
  "projects": "01_Projects",
  "areas": "02_Areas",
  "resources": "03_Resources",
  "archives": "04_Archives",
  "projectArchive": "archive",
  "tagDictionary": "Tag-Dictionary.json",
  "categoryDictionary": "Category-Dictionary.md",
  "inbox": "00_Inbox",
  "attachments": "99_Etc/attachments",
  "dailyNotes": "02_Areas/daily-notes",
  "misc": "99_Etc",
  "scope": "para"
}
```

레거시 `tow.json`은 위와 동일한 기본값 위에 병합됩니다. `tow config`는 `kind` 필드를 제외한 유효 설정을 출력합니다. `tow/config.json` 볼트는 기본적으로 `tow/tag-dictionary.json`과 `tow/category-dictionary.json`을 사용하며, 이전 `.tow/config.json` 볼트는 `.tow/tag-dictionary.json`과 `.tow/category-dictionary.json`을 사용합니다. 레거시 0.4.x 볼트는 마이그레이션하기 전까지 루트의 `tow.json`과 루트 사전 파일에서 계속 읽을 수 있습니다. 내 볼트에서 다른 값만 덮어쓰면 됩니다. 예를 들어 `Projects`, `Areas`, `Resources`, `Archives` 폴더와 `superseded` 프로젝트 이력 폴더, `meta/` 아래 사전 파일을 사용하는 볼트는 다음과 같이 설정할 수 있습니다:

```json
{
  "kind": "vault",
  "projects": "Projects",
  "areas": "Areas",
  "resources": "Resources",
  "archives": "Archives",
  "projectArchive": "superseded",
  "tagDictionary": "meta/Tag-Dictionary.json",
  "categoryDictionary": "meta/category-dictionary.json",
  "inbox": "Capture",
  "attachments": "Support/media",
  "dailyNotes": "Areas/journal",
  "misc": "Support"
}
```

네 개의 PARA 폴더 이름은 볼트 루트의 직계 하위 폴더를 가리킵니다. `projectArchive`는 `Projects/Search/superseded/`처럼 프로젝트 안의 이력 폴더 이름을 지정하며, 검색 범위 안의 어떤 깊이에 있든 이름이 일치하는 폴더가 해당됩니다. 사전 경로는 볼트 루트 기준의 파일 경로를 지정하며 끝에 `/`가 붙으면 거부됩니다. 두 사전 모두 JSON 형식이며, 태그 사전은 개념을 저장하고 카테고리 사전은 등록된 분류 값을 저장합니다. 각 형식은 [규약](../methodology.md)을 참고하세요.

`inbox`와 `misc` 역시 직계 하위 폴더 이름을 지정합니다. `attachments`와 `dailyNotes`는 볼트 내부의 비어 있지 않은 경로여야 하며, 절대 경로, `..`, 볼트 루트 자체는 거부됩니다. 다른 키를 변경해도 자동으로 바뀌지 않으므로 명시적으로 설정하세요. 이 값들은 기본 PARA 검색 범위를 넓히지 않으면서 수신함 정리, 첨부 파일 이동, 링크 제외 대상을 제어합니다.

`scope`는 경로를 지정하지 않은 검색과 검사가 읽는 범위를 정합니다. 기본값인 `para`는 네 개의 PARA 폴더만 읽습니다. `vault`는 인박스·보조 폴더·이력 폴더를 포함한 모든 노트 폴더를 읽습니다. 자신만의 폴더 구조를 유지할 때 사용하며, 이를 설정한다고 해서 TOW 스키마가 강제로 적용되지는 않습니다. 비공개·무시 대상 범위는 스캔 전에 여전히 필터링되어야 합니다.

보이는 `tow/` 폴더의 볼트 파일은 Obsidian Sync로 동기화되며 Obsidian 파일 탐색기에도 표시됩니다. 검색과 그래프에서 TOW 매뉴얼과 사전을 숨기고 싶다면 Obsidian의 "Excluded files" 설정에 `tow/`를 선택적으로 추가할 수 있습니다. 기존 `.tow/` 및 레거시 볼트도 계속 사용할 수 있으며, `tow migrate`로 `tow/`로 옮기기 전에 모든 기기에서 Tag Ontology 플러그인을 0.10.1 이상으로 업데이트하세요. 플러그인에는 별도의 "Dictionary path" 설정이 있으므로 TOW에 설정한 `tagDictionary`와 일치시켜야 합니다. 플러그인 0.10.1 이상은 `tow/tag-dictionary.json`과 기존 기본 경로를 자동으로 감지하지만, 사용자 지정 경로는 양쪽 모두에 설정해야 합니다. 플러그인 사이드바에서 태그를 추가하거나 이름을 바꾼다면 "Kebab-case tag names" 설정(0.11.0 이상)을 켜서 새 이름이 TOW가 검사하는 `--names kebab` 규칙을 따르도록 하세요.

### 새 볼트 또는 기존 볼트 시작하기

설치만으로는 어떤 볼트 파일도 생성되지 않습니다. frontmatter나 사전 없이도 검색과 본문 작업을 바로 시작할 수 있습니다. 설정을 원할 때 `tow-setup`을 선택하면 에이전트가 폴더·파일 이름만 확인한 뒤, 빈 볼트를 포함해 **PARA 사용 여부를 먼저 묻습니다**.

| 선택 | 설정 방식 |
| --- | --- |
| PARA | 기존 폴더를 재사용·매핑하거나 없는 폴더를 제안합니다. 선택 사항인 인박스와 사전은 별도로 선택합니다. |
| 자체 레이아웃(빈 볼트 포함) | 기존 폴더와 노트를 유지합니다. 헬퍼 검색을 위한 `{"scope": "vault"}`만 제안합니다(`init --scope vault`가 이를 기록). |

승인하기 전에는 아무것도 기록하지 않습니다. PARA, TOW 메타데이터 스키마, 태그 온톨로지는 서로 독립적으로 선택할 수 있습니다. 설정 단계에서는 노트를 옮기거나 속성을 추가하지 않습니다. 선택한 목적지로 노트를 분류해 옮기는 작업은 두 레이아웃 모두에서 `tow-ingest`가 담당합니다.

헬퍼는 호환성을 위해 PARA 기본 번들을 유지하므로, 설정이 없는 볼트에서 옵션 없이 `init`을 실행하면 PARA 폴더 생성을 미리 보기 합니다. 자체 레이아웃을 쓰려면 `init --scope vault`를 실행해 새 `tow/config.json`에 `"scope": "vault"`만 기록하고 인박스나 PARA 폴더를 만들지 않습니다. `--dictionaries`를 명시하면 두 개의 시작용 사전이 추가됩니다. `--scope`는 볼트에 TOW 설정이 아직 없을 때만 적용되며, 이후에는 설정 파일의 `scope`를 직접 수정하세요.

```bash
"$TOW" --root "$VAULT" init                                # PARA 미리 보기(쓰기 없음)
"$TOW" --root "$VAULT" init --scope vault                  # 자체 레이아웃 미리 보기(쓰기 없음)
"$TOW" --root "$VAULT" init --scope vault --dictionaries   # 선택적 사전 미리 보기
"$TOW" --root "$VAULT" init --scope vault --dictionaries --apply
```

미리 보기의 모든 항목을 승인한 뒤에만 `--apply`를 실행하세요. 더 작은 일부만 만들고 싶다면 추가 자산을 초기화하는 대신 스킬이 제시한 정확한 승인 파일 계획을 사용하세요.

## 프로젝트에 볼트 연결하기

프로젝트 메타데이터를 공유하면서도 개인 볼트 경로를 노출하지 않으려면 개인 연결을 사용하세요. 볼트 바깥의 프로젝트 세션에서는 먼저 `TOW_VAULT` 환경 변수를, 그다음 `~/.tow/config.json`을 확인해 볼트를 찾습니다(환경 변수가 우선합니다). 볼트 안에서 실행하면 가장 가까운 상위 볼트가 개인 연결보다 우선하며, 명시적으로 지정하려면 `--root`를 사용하세요. 개인 설정 파일의 형식은 `{"kind":"user","vault":"<absolute path>"}`입니다. 이 파일은 프로젝트 바깥에 위치하며 커밋해서는 안 됩니다.

프로젝트에서 `tow-setup`을 선택해 이름과 설정만 먼저 확인하도록 하세요. 연결된 볼트가 없다면 먼저 사용할 볼트를 지정하고 해당 볼트를 설정합니다. 그런 다음 연결을 미리 보고 승인 후에만 적용하세요:

```bash
TOW="/absolute/path/to/installed/tow/scripts/tow.py"
"$TOW" connect /absolute/path/to/vault
"$TOW" connect /absolute/path/to/vault --apply
"$TOW" connect
```

프로젝트 메타데이터는 사용자가 선택한 로컬 모드 또는 공유 모드에 따라 별도로 등록됩니다. 프로젝트 초기화 시 `.tow/.gitignore`가 생성되는데, 로컬 모드에서는 `*`를 기록해 `.tow/` 전체가 Git에 올라가지 않게 하고, 공유 모드에서는 `documents.local.json`만 기록해 추적되지 않는 문서의 태그만 제외합니다. 나중에 로컬 프로젝트를 공유로 전환하려면 `*`를 `documents.local.json`으로 바꾸세요. 파일 자체를 삭제하면 해당 로컬 태그가 커밋될 수 있습니다. 설정은 프로젝트에서 발견된 의존성·빌드 폴더에 대한 제외 규칙만 제안하며, 프로젝트 자체의 `.gitignore`, 프로젝트 문서, 호스트 설정은 수정하지 않습니다. 프로젝트에서는 `tow-query`가 연결된 볼트와 현재 프로젝트를 함께 검색하고, `tow-send-vault`가 승인 후 선택한 내용으로 새 볼트 노트를 만들 수 있습니다. 볼트 안에서는 검색이 해당 볼트로만 제한됩니다.

### 호스트 접근 권한 권장 설정

아래 내용은 사용자가 직접 적용할 수 있는 권한 힌트이며, TOW는 호스트 설정을 수정하지 않습니다. 읽기 권한은 의도한 볼트 범위에만 부여하고, 쓰기 권한은 노트 전송이 필요할 때만 설정된 노트 폴더에 부여하세요. 실제 볼트 루트와 노트 폴더 경로로 바꿔 적용합니다:

- **Claude Code:** 읽기: `Read(//<vault>/**)` 또는 `permissions.additionalDirectories`; 전송: `Edit(//<vault>/<note folder>/**)` 또는 호출별 승인.
- **Codex:** 기본 샌드박스는 워크스페이스 바깥의 읽기를 차단하지 않습니다. 쓰기에는 `sandbox_workspace_write.writable_roots`에 설정된 볼트 노트 폴더를 추가하거나 승인이 필요합니다. Permission profiles는 베타 기능이며 MCP에는 적용되지 않습니다.
- **Antigravity:** `read_file(<vault>)`; 전송이 필요한 경우에만 `write_file(<vault>/<note folder>)` 권한 규칙을 추가합니다.

스킬과 TOW 자체는 OS 수준의 접근 경계를 제공하지 않습니다. 보장 범위는 TOW의 워크플로와 명령에 한정되며 임의의 셸 명령은 파일 도구 규칙을 우회할 수 있습니다. 프로세스를 제약할 수 있는 것은 호스트 샌드박싱이나 OS 권한뿐입니다. 접근 거부를 우회하지 말고, 해당하는 호스트 권한 안내를 보고한 뒤 중단하세요.

## 볼트 파일을 `tow/`로 옮기기

`.tow/` 또는 레거시 0.4.x 루트 파일을 사용하는 볼트는 옮기지 않아도 계속 읽을 수 있습니다. 마이그레이션하기 전에 `tow/tag-dictionary.json`을 인식할 수 있도록 **모든 기기에서 Tag Ontology Obsidian 플러그인을 0.10.1 이상으로 업데이트하세요**. `tow --root <vault> migrate`로 계획을 미리 보고, 전체 계획을 검토한 뒤 `tow --root <vault> migrate --apply`로 적용합니다. 마이그레이션은 파일을 보이는 `tow/`로 복사·변환하고, 루트의 `Tag-Dictionary.md`와 Markdown 카테고리 규칙 문서 본문을 `tow/tags.md`와 `tow/categories.md`에 덧붙이며, 기존 파일은 그대로 유지합니다. 그 시점부터 TOW는 `tow/`만 읽고 쓰므로 남아 있는 원본(루트 `Tag-Dictionary.json`, `.tow/`)은 더 이상 갱신되지 않습니다. 따라서 이후에는 `tow/tag-dictionary.json`을 편집하고 플러그인도 이 경로를 가리키도록 설정하세요. 볼트에 PARA 폴더가 없다면(예: Tag Ontology 플러그인만 사용하던 볼트) 마이그레이션 후 검색 범위가 비어 있다고 미리 보기에서 경고합니다. 이 경우 `migrate --scope vault`를 선택해 새 `tow/config.json`에 `"scope": "vault"`를 기록하거나, 이후 `init`으로 PARA 폴더를 생성하세요. `--scope`는 `tow.json`에 아직 `scope`가 없는 루트 파일 볼트에 적용되며, `.tow/` 또는 `tow/` 볼트에서는 해당 설정 파일의 `scope`를 직접 편집합니다. 기존 파일을 제거한 뒤에는 원래 Markdown 파일을 가리키던 노트 링크를 업데이트하세요. 모든 기기에서 플러그인이 0.10.1 이상임을 사용자가 확인한 뒤에만 별도의 승인 작업으로 기존 파일 제거를 진행합니다. `migrate --remove-legacy`로 미리 보고 복사본을 검증한 뒤에만 적용하세요. 여기에는 `.tow/` 원본과 모든 레거시 루트 파일이 포함됩니다.

## 설정 점검하기

TOW 0.6.0과 `tag-ontology` 0.3.2에는 `doctor` 명령이 없습니다. 아래의 읽기 전용 점검 항목 중 해당하는 것을 실행하세요. 사용자 지정 스키마에는 TOW lint를 건너뛰고, 온톨로지를 선택하지 않았다면 사전 검사를 건너뛰세요. 사용할 수 없거나 해당하지 않는 점검은 통과나 설치 실패로 보지 않습니다.

**1. 런타임 버전 확인 — 터미널(Node/npm은 온톨로지·파싱 기능 사용 시에만 필요):**

```bash
python3 --version
node --version
npx --yes tag-ontology@0.3.2 --version
```

마지막 명령은 `0.3.2`를 출력해야 합니다. 이 명령은 npm CLI 실행 가능 여부만 확인하며 볼트 자체는 검사하지 않습니다.

네트워크가 차단된 샌드박스(예: Codex 기본 환경)에서는 npx가 CLI를 내려받을 수 없으며, TOW는 1초 이내에 중단하고 이를 알립니다. TOW 명령에 네트워크를 허용하거나 `TOW_TAG_ONTOLOGY`를 로컬 빌드로 지정하세요.

**2. 설치된 헬퍼 확인 — 터미널:**

`--help`와 `config`는 모든 볼트에 적용됩니다. 아래의 `lint` 및 사전 명령은 임의의 사용자 지정 필드가 아니라 채택하고 초기화한 TOW 기능에만 적용됩니다.

위 호스트 설치 정보를 참고해 `scripts/tow.py` 경로를 찾고, 아래 두 절대 경로를 실제 값으로 바꾸세요. `TOW` 변수에는 스크립트 경로만 넣고 실행 시 따옴표로 감싸면 공백이 포함된 경로를 포함해 bash와 zsh 모두에서 동작합니다.

```bash
TOW="/absolute/path/to/installed/tow/scripts/tow.py"
VAULT="/absolute/path/to/vault"
"$TOW" --help
"$TOW" --root "$VAULT" config
"$TOW" --root "$VAULT" search "tag:<tag>"
"$TOW" --root "$VAULT" lint
"$TOW" --root "$VAULT" ontology check --json
"$TOW" --root "$VAULT" ontology usage --json
```

| 점검 항목 | 의미 |
| --- | --- |
| `--help` | Python 헬퍼가 정상 실행되며 `connect`, `project`, `send`, `lookup`, `migrate` 등 볼트·프로젝트 명령 목록을 출력합니다. |
| `config` | 병합된 유효 설정을 출력합니다. 실제 폴더·사전과 비교해 보세요. 이 명령은 해당 파일의 존재 여부까지는 검증하지 않습니다. |
| `lint` | CLI로 노트를 파싱해 분류 값, 필드 범위, 중복 태그, 태그 개수를 검사합니다. 문제가 없으면 `OK`, 읽은 노트가 없으면 `no notes checked`를 출력합니다. |
| `ontology check --json` | 태그 사전을 검증합니다. 이상이 없으면 `ok: true`와 빈 `issues` 배열이 반환됩니다. |
| `ontology usage --json` | 제외 항목을 뺀 설정 검색 범위를 읽어 frontmatter와 본문 태그를 사전과 비교합니다. 결과와 실제 읽은 범위를 확인하세요. |

이 명령들은 볼트를 수정하지 않습니다. 단, npm이 패키지 캐시를 기록할 수는 있습니다. 규약이나 태그 관련 지적 사항은 볼트 내용에 관한 것이며 그 자체로 플러그인 설치 실패를 뜻하지 않습니다. frontmatter가 없는 노트는 헬퍼의 규약 lint에서 건너뛰며, `tow-check`가 직접 검사합니다. 서식, 링크, 태그 계층의 의미 검토에는 여전히 스킬의 확인이 필요합니다.

경로를 생략한 위 점검 명령은 설정된 검색 범위(기본값은 PARA 폴더)를 스캔합니다. `scope: para`인데 PARA 폴더가 없으면 범위가 비어 있게 됩니다. 이 경우 `lint`, `find`, `ontology show`, `ontology scan`은 경고를 출력하고 볼트 레이아웃에 맞는 해결 방법을 안내하며, 경로 없는 `ontology usage`는 모든 태그를 미사용으로 잘못 표시하는 대신 종료 코드 2로 중단하고, `lookup`은 결과 없음 대신 볼트를 `unavailable` 항목에 표시합니다. 폴더나 노트 경로를 직접 지정하면 계속 동작합니다. CLI는 `.gitignore`를 자동으로 적용하지 않으므로, `lint`와 `ontology scan`에는 승인된 정확한 경로를 사용하세요. `usage <paths>`는 미사용 태그 감지를 위해 여전히 제외 항목을 뺀 전체 설정 범위를 읽으며, `show`도 `--notes` 없이 실행해도 동일합니다. 따라서 전체 읽기 범위가 승인되었거나 사전에 안전하게 제외된 경우에만 실행하세요. 그렇지 않다면 범위를 지정한 `scan`과 관련 사전 항목만 확인하고 전체 집계 검사는 수행 불가로 보고합니다. `find`에는 경로·제외 옵션이 없으므로 전체 검색 범위가 승인되지 않았을 때는 범위 지정 `ontology scan`을 사용하세요. 자세한 내용은 [범위 규칙](../methodology.md#scope-before-reading-note-contents)을 참고하세요.

호스트에 동일한 점검을 요청할 수도 있습니다:

```text
내 볼트는 /absolute/path/to/vault야. 설치된 TOW 헬퍼를 사용해서
런타임 버전, 유효 설정, 사전 무결성, 노트 태그 사용 현황을 점검해 줘.
설정된 경로가 실제로 존재하는지도 확인하고, 파일을 수정하지 말고 결과만 보고해 줘.
```

## 내용 보존과 선택적 사후 관리

기본 유지 관리 경로는 선택한 frontmatter와 서식만 변경합니다. Markdown, 수식, 코드, 표의 **내용**은 그대로 유지되며 모호한 수정 사항은 보고만 합니다. `tow-check`는 문장을 다시 쓰거나 수식을 단순화하거나 알고리즘을 고치거나 빈 셀을 채우지 않습니다. 기존 표 정렬을 포함한 표현 방식은 사용자의 규칙과 템플릿을 따릅니다.

메타데이터만 수정할 때는 먼저 원본의 비공개·무시 경계를 유지하는 임시(scratch) 위치를 선택하세요. Git으로 관리되는 볼트에서는 복사 전에 예정된 스냅샷 경로가 `git check-ignore`를 통과해야 하며, 숨김 이름만으로는 충분하지 않습니다. 보호 설정이 없다면 복사하거나 무시 규칙을 바꾸기 전에 먼저 제안합니다. 승인 후 `BATCH`를 보호된 볼트 상대 경로로 설정하고 독립적인 스냅샷을 준비한 뒤 다음을 실행합니다:

```bash
"$TOW" --root "$VAULT" verify-body "$BATCH/before.md" "$BATCH/candidate.md"
```

종료 코드 0은 본문 바이트가 동일함을, 1은 본문이 변경되었음을, 2는 비교가 유효하지 않거나 수행할 수 없음을 의미합니다. 두 파일 모두 볼트 내부에 있어야 하며 서로 독립적이어야 합니다(자기 자신 비교나 하드 링크 비교 불가). 이 명령은 Node, 사전, `tow.json` 없이도 동작하지만 YAML 변경의 유효성이나 서식 수정의 의미적 동등성까지는 검증하지 않습니다. 작업별 상세 검증 기준은 [정확한 보존 계약](../preservation.md)을 참고하세요.

`tow-edit`, `tow-merge`, `tow-ingest`, `tow-review`는 이름을 유지한 채 선택적 [사용자 주도 사후 관리](../post-curation.md) 워크플로로 사용합니다. 작업 종류, 대상 파일, 실제로 사용하는 템플릿·규칙을 명시하세요. 원문 그대로 파일 정리만 할 때는 선택한 목적지만 있으면 되며 작성 템플릿은 필요하지 않습니다. 본문 생성, 이미 작성된 절의 재작성, 병합·분할, 허브 노트 생성은 별도의 명시적 선택 사항이며 정리·lint·리뷰의 부수 효과로 실행되지 않습니다.

## 스킬 사용하기

먼저 스킬을 명시적으로 선택한 뒤 볼트 루트와 작업할 파일·폴더를 지정하세요. Claude는 모든 스킬 앞에 `/tow:`를 붙이고, Antigravity는 `/`를 사용하며, Codex는 `$` 또는 `/skills`에서 선택합니다.

| 스킬 | 스킬 선택 후 요청 예시 |
| --- | --- |
| `tow-setup` | "/absolute/path/to/vault를 설정해 줘. PARA 사용 여부를 묻고, 기존 레이아웃을 유지한 채 승인한 파일만 생성해 줘." |
| `tow-query` | "카테고리나 개념 태그로 RAG 관련 프로젝트 노트를 찾아 줘. 대체된 문서는 제외하고, 일치한 노트를 읽은 뒤 경로와 개수를 알려 줘." |
| `tow-check` | "이 두 노트의 frontmatter, 제목, 표, 수식, 깨진 참조를 검사해 줘. 먼저 보고만 하고 수정하지 마." |
| `tow-tag-suggest` | "이 노트에 어울리는 개념 태그를 추천해 줘. 추가와 제거를 구분하고 이유를 설명한 뒤 내 선택을 기다려 줘." |
| `tow-tag-sync` | "이 폴더의 태그를 사전과 대조해 줘. 새 항목과 별칭 정리를 제안하고, 상위+하위 태그 쌍을 각 노트의 제목 구조와 비교해 검토한 뒤 승인을 기다려 줘." |
| `tow-classify` | "이 노트들에 맞는 카테고리를 제안해 줘. 먼저 등록부터 하고, 기존 노트 소급 변경은 따로 물어봐 줘." |
| `tow-link` | "이 폴더에서 기존 언급에 위키링크를 연결해 줘. 수정 전에 대상, 건너뛴 항목, 모호한 항목, 누락된 대상을 보여 줘." |
| `tow-edit` | "Templates/Concept.md를 기준으로 선택한 출처에서 비어 있는 Examples 절만 채워 줘. 이미 채워진 내용과 메타데이터는 모두 보존해." |
| `tow-merge` | "이 두 노트를 비교해 줘. 병합 전략, 유지되는 사실, 손실 가능성을 보여 주고 건별 선택을 기다려 줘." |
| `tow-review` | "이 도메인에서 소유권, 중복, 누락된 허브, 고립 노트를 검토해 줘. 파일을 바꾸기 전에 개선안을 제안해 줘." |
| `tow-ingest` | "설정된 인박스의 최상위 캡처 파일들을 정리할 계획을 세워 줘. 메타데이터, 목적지, 첨부 파일, 링크까지 포함해 줘." |
| `tow-send-vault` | "선택한 이 프로젝트 노트를 연결된 볼트에 새 노트로 보내 줘. 선택한 본문을 그대로 보존하고 쓰기 전에 전체 제안을 보여 줘." |

명확한 `tow-edit` 요청은 사용자의 규칙·템플릿·출처와 보존 경계가 이미 확정된 경우에만 선택한 본문 편집을 허용합니다. 규칙이 빠져 있으면 기본 템플릿으로 대체하지 않고 먼저 질문합니다. 리뷰는 구체적인 후속 작업이 선택되기 전까지 읽기 전용으로 유지됩니다. 그 밖의 수정 워크플로는 모두 먼저 제안을 보여 줍니다. 인박스 정리나 리뷰의 일괄 승인에서도 병합 건별 선택, 별도의 폐기 확인, 별도의 소급 분류 결정은 그대로 유지됩니다. 무시되거나 비공개로 설정된 캡처 파일은 명시적으로 선택해야 하며, 추적·공개 범위로 이동하는 경우 계획에 이를 밝혀야 합니다. 공유 첨부 파일은 별도 승인이 없으면 원래 위치에 둡니다.

예를 들어 Claude Code에서 `/tow:tow-tag-suggest`를 선택한 뒤 노트를 지정합니다. 제안이 나오면 "`semantic-chunking`만 추가하고 `information-retrieval`은 제거해 줘. 나머지 태그와 본문은 유지해."처럼 정확한 변경 사항을 선택하세요. `tow-tag-sync`는 승인된 변경을 적용하기 전에 사전 변경 계획을 사용합니다. 승인 절차는 스킬 지침의 일부이며, 실제 도구 접근 제어와 권한 확인 프롬프트는 호스트가 담당합니다.

수동 검색은 다음과 같이 실행할 수 있습니다:

```bash
"$TOW" --root "$VAULT" find ai/rag --type project
"$TOW" --root "$VAULT" find --type project --status in-progress
"$TOW" --root "$VAULT" ontology show rag --notes --json
```

첫 번째 명령은 `category` 필드로 필터링하고, 세 번째 명령은 개념 태그와 그 하위 개념을 따라갑니다. 예시 값은 실제 사전에 등록되어 있어야 합니다. 노트 스캔은 기본적으로 설정된 검색 범위를 사용합니다. PARA 범위에서는 `--all`을 추가하지 않으면 `find`와 `ontology show`가 프로젝트 아카이브 폴더를 건너뛰며, 자유 레이아웃(`vault`) 범위에서는 이력 이름의 폴더도 포함합니다. `find`는 frontmatter 태그만 다루고, `ontology scan`은 frontmatter와 본문 태그를 구분하며, `show`와 `usage`는 둘 다 집계합니다. `show --exact`는 출력되는 노트 경로만 좁히며 읽기 범위나 롤업 집계 수는 줄이지 않으므로 온톨로지 조회 전에 위의 범위 규칙을 따르세요. 자연어 `tow-query`는 속성·본문 태그·텍스트 검색에 네이티브 [Obsidian CLI 검색](https://obsidian.md/help/cli)을 우선 사용하고, 사용할 수 없으면 범위 지정 파일 검색으로 폴백한 뒤 정확한 조건을 검증합니다. 사전이나 초기 설정 없이도 동작하며, 사용자 지정 속성을 보존하고 추론된 후보를 구분해 보여 줍니다. 자세한 내용은 [검색 동작](../../skills/tow-query/SKILL.md)을 참고하세요.

## 업데이트

터미널에서 아래 명령을 실행하세요. 설치된 플러그인만 업데이트하며, 볼트 마이그레이션이나 TOW 편집 워크플로를 실행하지는 않습니다.

### Claude Code

```bash
claude plugin update tow@tag-ontology-wiki
claude plugin details tow@tag-ontology-wiki
```

서드파티 마켓플레이스는 기본적으로 자동 업데이트가 꺼져 있습니다. 자동 업데이트를 켜려면 Claude Code 세션에서 `/plugin`을 열고 Marketplaces 탭에서 해당 마켓플레이스를 선택한 뒤 자동 업데이트를 활성화하세요. 셸의 `claude plugin marketplace update`는 카탈로그 목록만 새로 고치므로 TOW를 업데이트하려면 위의 `plugin update` 명령을 사용해야 합니다. Claude는 플러그인 버전별로 캐시하므로, 배포된 패키지 변경 사항이 일반 업데이트로 기존 설치에 반영되려면 버전 번호가 올라가야 합니다. 자세한 내용은 [Claude Code 업데이트 안내](https://code.claude.com/docs/en/discover-plugins#keep-plugins-updated)를 참고하세요.

### Codex

```bash
codex plugin marketplace upgrade tag-ontology-wiki
codex plugin add tow@tag-ontology-wiki
codex plugin list --json
```

설정된 Git 마켓플레이스를 먼저 갱신한 뒤 해당 스냅샷에서 TOW를 추가하세요. 마켓플레이스 갱신과 플러그인 설치는 별도의 작업이므로 `add`만 반복하는 것은 명시적인 마켓플레이스 갱신이 아닙니다. 기존 세션이 자동으로 바뀌었다고 가정하지 말고 반환된 설치 정보를 확인하세요. 마켓플레이스 관리는 [OpenAI 공식 문서](https://developers.openai.com/plugins/build/plugins)를 참고하세요.

### Antigravity

```bash
agy plugin install https://github.com/tag-ontology/tag-ontology-wiki
agy plugin list --json
```

확인된 Antigravity CLI에는 별도의 플러그인 업데이트 하위 명령이 없습니다. 같은 GitHub 소스에서 다시 설치한 뒤 결과 버전을 확인하세요. 동일한 호스트 네이티브 재설치 방식은 [Superpowers Antigravity 안내](https://github.com/obra/superpowers#antigravity)에서도 확인할 수 있습니다.

업데이트 후에는 새 호스트 세션을 시작하고 [플러그인 로드 확인](#플러그인-로드-확인)을 진행하세요. 이전 버전이 계속 남아 있다면 문제를 제보하기 전에 호스트 버전, 명령 출력, 설치된 플러그인 버전을 기록해 두세요. 카탈로그 새로 고침이 성공했다는 것만으로는 설치된 플러그인이 새 버전으로 올라갔음을 보장하지 않습니다.

## 문제 해결

| 증상 | 확인 사항 |
| --- | --- |
| 호스트에 플러그인 명령이 없음 | 호스트의 도움말과 버전을 확인하고 플러그인을 지원하는 클라이언트를 사용하세요. |
| 스킬이 표시되지 않음 | TOW가 활성화되어 있는지 확인하고, 새 세션을 시작한 뒤 명시적으로 스킬을 선택하세요. |
| 사전 누락 / 예상과 다른 검색 결과 | 볼트 지정 경로와 검색 범위를 확인하세요. 선택적 사전이 없어도 검색은 막히지 않습니다. 선택한 사전 초기화는 `tow init --dictionaries`로 미리 볼 수 있습니다. |
| `search scope is empty` 경고 또는 오류 | 기본 `para` 범위에서 PARA 폴더를 찾지 못했습니다. 기존 레이아웃을 유지하려면 `"scope": "vault"`(`init --scope vault`, `migrate --scope vault` 또는 설정 파일)를 사용하고, PARA 폴더를 만들려면 `tow init`으로 미리 보세요. |
| `npx`를 찾을 수 없음 / npm 오류 | 호스트 `PATH`의 Node·npm 설치 상태, 레지스트리 접근 가능 여부, 캐시 권한을 확인하고 변경 전에 npm 오류 메시지를 먼저 읽어 보세요. |
| `send destination must be … under a configured note folder` | `tow send`는 `"scope": "vault"`일 때도 `projects`, `areas`, `resources`, `inbox`로 지정된 폴더 아래에만 쓸 수 있습니다. 원하는 폴더로 보내려면 볼트 설정에서 이 키 중 하나를 해당 폴더 이름으로 지정하세요. |
| 호스트 할당량 초과 또는 권한 거부 | 호스트에서 해결하되, 승인은 의도한 볼트와 명령 범위로만 제한해 유지하세요. |

위 예시는 macOS의 Claude Code 2.1.310, Codex CLI 0.159.2, Antigravity CLI 1.4.12에서 확인되었습니다. 합성 볼트 검증 결과와 한계는 [평가](../evaluation.md)를 참고하세요. 설치 명령 공식 참고 자료: [Claude Code](https://code.claude.com/docs/en/plugins/publish), [Codex](https://developers.openai.com/plugins/build/plugins), [Antigravity](https://antigravity.google/docs/plugins).
