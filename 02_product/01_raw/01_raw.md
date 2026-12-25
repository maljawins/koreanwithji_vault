# 01_raw 인덱스

> 이 폴더는 **강의를 만들 재료가 되는 원본 자료 저장소**다. 레슨별 자료는 현행 1,470개, 제외 보존 269개다. 안내문과 범용 참고 자료는 이 수치에서 제외한다.
> 에이전트는 여기서 **읽기만 한다.** 작업 산출물은 `02_course_creation`에 쓴다.
> 최종 갱신: 2026-11-09

---

## 이 폴더가 만들어진 전제 3가지

1. **Obsidian Vault는 `.md`만 읽는다.** 그래서 보유한 모든 자료(PPT, DOCX, PDF, Zoom 녹화 영상)를 `.md`로 변환해 두었다.
2. **시각 정보 보존이 중요하다.** 단순 텍스트 변환 도구(`markitdown`)만 쓰면 슬라이드와 영상 속 그림이 "그림1, 그림2"로만 남아 시각 정보가 유실된다. 그래서 핵심 자료는 **Gemini Vision API**로 이미지의 시각적 의미까지 텍스트로 추론해 보존했다.
3. **"일맥상통하게 병합"의 뜻.** 한 레슨에 대한 여러 출처(PPT, Script, 영상)를 서로 모순 없이 하나의 `.md`로 통합했다는 뜻이다. 목표는 **LLM이 그 파일 하나만 읽고 레슨 전체를 이해하는 것**이다.

---

## 폴더 구조

```
01_raw\
├─ 01_raw.md              ← 이 파일. 폴더 인덱스
├─ 01_by_level_lesson\    ← 레슨별로 정리된 자료 (핵심). 레벨 16개, 레슨 폴더 191개
├─ 02_ext_sources\        ← 레슨에 매이지 않는 범용 참고 자료
└─ 03_original_PDF\       ← 변환 전 원본 PDF 보관
```

---

## 1. 01_by_level_lesson (핵심 자료)

강의 레슨 하나가 폴더 하나다. 그 안에 **자료 출처별 트랙 폴더**가 들어 있다. 현행 폴더와 _unmapped의 레슨 구조는 별도 파일 Korean Course Curriculum Map_V8.xlsx를 따른다. _unmapped는 해당 V8 레슨에서 제외한 자료이며 현행 매핑 수에서 제외한다.

```
01_by_level_lesson\
└─ Level_1\
    └─ 9_Verb_101\
        ├─ 01_Ji_draft\   ← 과거 Draft: 교수 방식·용어·비유 참고
        ├─ 02_yt_md\      ← 유튜브 영상 변환본
        └─ 03_Amira\      ← 1:1 학생 Amira 레슨 자료
```


Hangul 현행 자료는 `01_by_level_lesson/02_Hangul/`다. [확정 배치표](01_by_level_lesson/02_Hangul/Raw_files_new.xlsx)의 `새매핑`은 Ji의 지정이고 `반영 Ref_No`·`반영 폴더 위치`는 적용 결과다. 현행 사본은 56개(폴더 기준, 2026-12-03)이고 추가 미매핑 4개와 구분하며, 추가 4개는 `01_by_level_lesson/_unmapped/02_Hangul/`에 보존한다. 이전 매핑 원본은 Ji의 아카이브에 있고 현재 레슨 자료로 사용하지 않는다. 공통 발음 팁은 새 2·3·4번 사본으로 연결한다.

### 레벨별 레슨 수 (폴더 기준)

| 레벨 | 레슨 | 레벨 | 레슨 | 레벨 | 레슨 |
|---|---|---|---|---|---|
| 00_VSL | 1 | Level_3 | 13 | Level_8 | 19 |
| 01_Intro | 2 | Level_4 | 14 | Level_9 | 12 |
| 02_Hangul | 7 | Level_5 | 13 | Level_10 | 13 |
| 03_Numbers | 7 | Level_6 | 11 | Level_11 | 21 |
| Level_1 | 20 | Level_7 | 11 | Level_12 | 17 |
| Level_2 | 10 | | | **합계** | **191** |

> 이 표는 **현재 매핑된 레슨 폴더 실측치**다. `01_by_level_lesson/_unmapped/`의 보존 자료는 레슨 수·아래 트랙별 매핑 수에서 제외한다. 커리큘럼 정본은 [`02_course_creation/00_curriculum_and_index/Korean Course Curriculum Map_V8.xlsx`](../02_course_creation/00_curriculum_and_index/Korean%20Course%20Curriculum%20Map_V8.xlsx)이며, 둘이 어긋나면 xlsx가 이긴다.

### 트랙별 자료 수

| 트랙 | .md 개수 |
|---|---|
| `01_Ji_draft` | 63 |
| `02_yt_md` | 796 |
| `03_Amira` | 331 |
| `04_HTSK` | 275 |
| `05_Reddit` | 3 |
| `06_ext_sources` | 6 |

**주의 2가지**
1. **빈 트랙 폴더는 만들지 않는다.** 레슨 안에 `01_Ji_draft`, `02_yt_md`, `03_Amira`, `04_HTSK`, `05_Reddit`, `06_ext_sources` 중 특정 트랙 폴더가 없으면 그 레슨에는 해당 출처의 자료가 매핑되지 않았다는 뜻이다(폴더 자체를 안 만들어 표시). 반드시 폴더 존재로 자료 유무를 확인하고, 없으면 없다고 보고한다. Ji가 직접 가져오거나 md 변환을 통해서 가져오지 않는 이상 임의로 폴더나 파일을 만들지 않는다.

---

### 1-1. `01_Ji_draft` (과거 Draft·설명 참고)

Ji가 직접 작성해 둔 **현재 기획을 반영하지 않는 과거 Draft** 모음이다. 현재 레슨 기획의 정본이 아니다.

- Draft가 있는 레슨도 있고 없는 레슨도 있다. 초반부 레벨일수록 완성도가 높다. 1차 Drafting 이후 커리큘럼 맵이 바뀌어서 Draft가 없는 레슨도 있다.
- **참고할 것:** Ji가 한국어를 가르치는 방식, 사용하는 용어와 비유. 구체적인 사용 기준과 방법이 불확실할 때는 Ji에게 확인을 요청한다.
- **판단 근거로 쓰지 않을 것:** 현재 Ji의 레슨 의도·핵심 메시지·학습범위·설명 순서. 완성도나 파일 보유 여부를 근거로 현재 기획의 공란을 채우지 않는다.
- 같은 레슨의 `03_Amira`에 Lesson Script가 매핑되어 있으면 복사된 부분을 독립된 근거로 중복 계산하지 않는다. Ji가 직접 쓴 도입부도 설명 방식의 참고이며 현행 Intro로 자동 채택하지 않는다. 이 확인을 이유로 raw 본문을 삭제하거나 편집하지 않는다.
- 현재 `01_Ji_draft` 파일 수는 실제 폴더를 세어 기록한다. 삭제된 파일은 `01_Ji_Draft_index.xlsx`의 현재 매핑 상태와 `이전_매핑`의 Draft 보유여부에 반영한다.
- 과거 Level 1-1 *How Korean works*, Level 2-1 *은/는 & 이/가*, Level 2-2 *TSV Sentence Structure #1 - The Rule of Three*도 같은 참고 역할로 읽는다. 현재 대사 품질 비교 기준인 `examples/`의 지정 1-1 golden sample은 [코스 제작 지도](../02_course_creation/02_course_creation.md)에서 별도로 확인한다.
- **"Context Markers", "TSV Sentence Structure"와 "Rule of Three"는 Ji가 직접 만든 용어다.** 특히 "Rule of Three"는 강의 전반에 걸쳐 incorporate될 central concept이다. 임의로 다른 이름으로 바꾸지 않는다.

### 1-2. `02_yt_md`

- 커리큘럼 맵에 매핑된 유튜브 영상을 `.md`로 변환해, 맵의 폴더 구조와 일치하게 정리한 자료.
- 단순 YouTube transcript만으로는 에이전트가 영상 내용을 이해할 수 없다. 그래서 **Gemini Vision**으로 시각 정보까지 캡처했다.
- 변환 규칙과 파이프라인은 [`_vault_setup/01_md_convert/korean_yt_md_guide.md`](../../_vault_setup/01_md_convert/korean_yt_md_guide.md)가 단일 출처다.

### 1-3. `03_Amira`

Ji가 직접 1:1로 가르친 학생 **Amira**와의 Zoom 레슨 자료를 `.md`로 변환한 모음이다. 원본은 PPT, Lesson Script, Zoom 녹화 영상 3종이다.

이 트랙에는 **3가지 자료 형태**가 있다.

| 형태 | 파일명 패턴 | 내용 |
|---|---|---|
| 1 | `Lesson script.md` | 레슨 전에 미리 써둔 `Script.docx`를 `markitdown`으로 단순 변환한 것. PPTX 원본은 PDF로 변환하여 02_product\01_raw\03_original_PDF\02_1on1_PDF 에 보관했다.|
| 2 | `1on1 lesson XX_XXXX [PPT+Script 통합].md` | **레슨 진행 전 준비 자료(Script + PPT)만** 통합한 것. Zoom 녹화본은 쓰지 않았다. 슬라이드를 이미지로 추출해 Gemini Vision(Flash)으로 시각적 의미를 추론한 뒤 Script와 병합했다 |
| 3 | `Amira_DayXX_XXXX_PartX_Lesson.md` | **실제 진행한 Zoom 녹화 영상**의 내용. Gemini Vision으로 시각 정보를 해석하고, Ji와 Amira가 실제 발화한 내용을 토대로 레슨을 재구성했다 |

**예외 사례들 (녹화 누락 복원)**

| 세션 | 누락 유형 | 처리 |
|---|---|---|
| Day 10 (0322) | 앞부분 누락 | Part 1 앞부분 녹화 미시작. 도입부를 `[PPT+Script 통합].md`로 복원하고 `⚠ Recording started mid-lesson` 배너 삽입 |
| Day 20 (0707) | 앞부분 누락 + Script 없음 | 동일하게 head-clip 처리. **Script 파일 자체가 없어** 세션 18·19·21을 few-shot 예시로 삼아 Gemini로 Script를 합성 생성한 유일한 세션 |
| Day 05-06 (0226) | 끝부분 누락 | Part 3 전체 미녹화. `⚠ NO ZOOM RECORDING` 배너 + PPT+Script로 복원 |
| Day 12 (0406) | Part 1 누락 | Part 2만 실제 영상 존재. Part 1을 PPT+Script로 복원 + 배너 |
| Day 17 (0507) | Part 2 누락 | Part 1·3은 존재. Part 2를 대본으로 복원 + 배너 |

> Day 20의 Script는 **AI가 생성한 것**이다. Ji가 실제로 말한 내용이 아니므로 brand voice 근거로 쓰지 않는다.

### 1-4. `04_HTSK`

howtostudykorean.com의 모든 Unit과 레슨을 `.md`로 변환한 자료다.

### 1-5. `05_Reddit`

Reddit에서 Obsidian Web Clipper로 가져온 .md. 2026-09-02 기준 4개뿐이다.

### 1-6. `06_ext_sources`

`02_ext_sources/02_한글`의 공식 자료를 레슨별 사본으로 연결하는 트랙이다. 현재 Hangul의 매핑된 사본은 **6개**다. 2026-12-03 Ji 결정으로 원본 「한글 맞춤법 표준어 해설 규정」에서 레슨마다 해당 조항만 발췌했다: Hangul-2·3·4·5는 `표준 발음법 발췌.md`, Hangul-6은 `표준 발음법 발췌.md`와 `한글 맞춤법 발췌.md`(띄어쓰기, 사이시옷 표기). 이전 외부 자료 3개는 Ji가 옮긴 `_archive/Hangul_curriculum_update_20261030/02_Hangul/`에 보관되어 있다. 기존 `EXT-HG-xx-yy` 식별자는 유지하며 가운데 숫자를 현재 레슨 번호로 해석하지 않는다. 실제 매핑·사용 구간·원본 근거는 [`06_ext_sources_index.xlsx`](../02_course_creation/00_curriculum_and_index/06_ext_sources_index.xlsx)가 정본이다.

---

## 2. 02_ext_sources (범용 참고 자료)

특정 레슨에 매이지 않고 여러 레슨에 걸쳐 쓰이는 자료다.

### `01_공부법\` — 언어 학습법
| 파일 | 비중 |
|---|---|
| `Fluent Forever.md` | **중요.** 언어 학습법 베스트셀러 원문 |
| `Fluent Forever_학습법 정리.md` | **중요.** 책의 학습법을 정리한 것 |
| `Fluent Forever_사업 적용.md` | **중요.** 책 내용을 이 사업에 적용하는 방안 리포트 |
| `CosmoJina.md` | 단순 참고. 크리에이터 "코스모지나"의 언어 학습법 |

> Fluent Forever 3종은 **브랜드 교육 철학의 학술적 백본**이다. 활용 방침은 [`_about/01_brand.md`](../../_about/01_brand.md) §9가 단일 출처다.

### `02_한글\`
국립국어원 공식 자료. 한글 맞춤법, 발음 법칙, 외래어 표기법 규정집. 원본은 여기 보관하고, 현행 Hangul 매핑은 2026-12-03 Ji 결정으로 레슨마다 해당 조항만 발췌한 사본 6개(Hangul-2~6)이며, 이전 사본은 Ji의 아카이브에 보관되어 있다. 레슨별 매핑 정본은 [`06_ext_sources_index.xlsx`](../02_course_creation/00_curriculum_and_index/06_ext_sources_index.xlsx)다.

### `03_textbook\` — 교재 변환본
Gemini Vision으로 시각 정보까지 캡처했다. 단, **변환이 온전하지 않은 것이 있다.**

| 교재 | 상태 |
|---|---|
| Korean Grammar in Use (Beginner/Intermediate/Advanced) | 오류와 토큰 과다로 **변환 미실시.** 원본 PDF만 있음 |
| 연세한국어 1-1 | 동일 사유로 **변환 미실시.** 원본 PDF만 있음 |
| Conversational Korean grammar | 원본 298p 중 **133p까지만 변환됨. 검토 필요** |
| LP's Korean Language Learning | 원본 205p 중 **135p까지만 변환됨. 검토 필요** |
| TTMIK, Go Billy (Korean Made Simple) | 변환본 존재 |

### `04_about_korean\`
국립국어원 *Everything You Wanted to Know about the Korean Language* 변환본. 학습 자료가 아니라 한국어에 관한 정보 위주다.

---

## 3. 03_original_PDF (변환 전 원본)

`.md` 변환이 제대로 안 됐거나 원본 보관이 필요한 자료를 PDF로 모아둔 곳이다. **Obsidian은 `.md`만 읽으므로 LLM이 이 폴더를 직접 읽지는 않는다.** 재변환이 필요하거나 원본 대조가 필요할 때만 쓴다.

| 하위 폴더 | 내용 |
|---|---|
| `01_textbook\` | 위 §2 표에서 변환 실패·부분 변환으로 표시된 교재 6권의 원본 |
| `02_1on1_PDF\` | 1:1 강의 당시 PPT를 PDF로 변환해 보관. 내용은 이미 `03_Amira` 트랙의 `[PPT+Script 통합].md`에 Gemini Vision으로 통합돼 있다 |

> 1:1 레슨에서 쓴 PPT를 PDF로 변환해 이 폴더에 추가하였다.

---

## 자료 사용 규칙

1. **읽기 전용이다.** 이 폴더의 파일을 고치거나 새로 만들지 않는다. 산출물은 `02_course_creation`에 쓴다.
2. **출처를 반드시 남긴다.** 개념이나 예문을 가져오면 어느 트랙의 어느 파일에서 왔는지 기록한다. 근거 없는 내용은 만들지 않는다.
3. **`01_Ji_draft`는 교수 방식·용어·비유의 참고자료다.** 현재 기획의 근거와 구분하는 방법은 [자료 확인 지시서의 사용 기준](../02_course_creation/instructions/01_자료확인.md#ji-draft-reference)을 따른다. 대사 톤·발화 기준은 [04 대사](../02_course_creation/instructions/04_대사.md#2-말투의-기준과-참고-방법)를 따른다.
4. **트랙 폴더가 없으면 그 레슨에 해당 자료가 없다는 뜻이다.** 없으면 없다고 보고하고 다음 단계를 Ji에게 묻는다.
5. **PDF를 직접 읽어야 하면 Ji에게 먼저 알린다.** 토큰 소모가 크다.
6. **트랙별 index**는 `02_course_creation/00_curriculum_and_index`의 xlsx 5종과 `06_ext_sources_index.xlsx`가 관리한다. `06_ext_sources_index.xlsx`는 Hangul 외부자료의 현재 매핑과 미매핑 보존 위치를 관리한다. 자료 커버리지를 확인할 때 그쪽을 먼저 본다.
