# 타임트랙스

> **검수 제보 안내**  
> 오류나 어색한 문장을 찾으셨다면 [한글패치 검수자료 작성도구](https://grenholic.github.io/kr-patches/qa/)로 작성해서 보내 주세요.

**기종:** SFC · **최신:** v1.0A

![플레이 화면 미리보기](versions/v1.0A/preview/scroll-preview.gif)

[40장 모아보기 · 4×10](versions/v1.0A/preview/contact-sheet-4x10.png)

## 게임 소개

Time Trax is a 1994 action-platform video game developed by Malibu Interactive and published by Malibu Games for the Super Nintendo Entertainment System. The player controls Lambert across eight levels, apprehending enemies using a stunner weapon capable of sending them back to the future.

| 항목 | 내용 |
| --- | --- |
| 제작연도 | 1994 |
| 제작사 | Malibu Interactive |
| 장르 | 액션 게임, 횡스크롤 게임 |
| 게임 정보 출처 | [출처](https://www.wikidata.org/wiki/Q61467449) |

[전체 작품 목록](../../README.md)

## 버전 기록

| 버전 | 배포일 | 파일 수 | 전후 비교 |
| --- | --- | --- | --- |
| v1.0A | 2026-11-28 | 8 | — |

## v1.0A

**배포일:** 2026-11-28

### 배포 내용

    [패치별 적용 대상]
    files/(타임트랙스 KR v1.0A_01) Time Trax (USA).xdelta   →   일반판(파일명 기준)
    files/(타임트랙스 KR v1.0A_01) Time Trax (USA) 패처.html   →   일반판(파일명 기준)
    [/적용 대상]
    
    타임 트랙스 한글판 — 하단 안내문 잔흔 수정판
    배포명: 261128_TimeTrax_KO_02
    
    이번 수정
    SELMA 안내 패널의 한글 안내문 아래에 남아 있던 원문 PRESS ANY BUTTON의
    투명 자국74픽셀(y200)을 원래 패널 배경색으로 복원했습니다.
    한글 글꼴·번역 문장·그림자·팔레트와 게임 코드의 바이트는 이전판 그대로입니다.
    이전 ALL04와 달라진 ROM 바이트는 그래픽29, 타일맵19, 체크섬4로 총52바이트입니다.
    
    사용 방법
    1. 압축을 풀고 261128_TimeTrax_KO_02.sfc을 SFC 에뮬레이터에서 실행합니다.
    2. 원본에 직접 적용하려면 261128_TimeTrax_KO_02.xdelta을 xdelta 도구로 적용합니다.
    3. 오프라인 HTML을 쓰려면 TimeTrax_KO_Patcher.html을 로컬 브라우저에서 열고,
       헤더 없는 미국판 원본과 동봉 xdelta를 선택합니다. 원본·패치·결과의 해시를 검사합니다.
       HTML 내장 디코더의 Node 실행과 native xdelta 적용은 결과 전체 바이트가 일치했습니다.
       브라우저 화면 조작·파일 선택·다운로드 완료는 별도로 검증되지 않았습니다.
    
    대상 원본: Time_Trax_USA.sfc / 1,048,576바이트 / 미국판, 헤더 없음.
    다른 지역판이나512바이트 헤더가 붙은 파일은 대상이 아닙니다.
    업데이트 전 세이브는 복사해 보관하세요. SRAM 크기는8,192바이트로 유지했습니다.
    제거하려면 이전에 보관한 ROM으로 되돌리면 됩니다. 원본 파일은 수정하지 않습니다.
    
    이번 실제 실행에서 확인한 범위
    공식 MesenCE 2.2.1 코어에서 수정 후보를 직접 실행했고 exit0,
    122.451초, 정상 Stop/Release로 종료했습니다.
    타이틀·권리 안내·옵션·SELMA 대화·단계 이동·최종 보스전·승리 이벤트·제작진·
    한글 마지막 카드와 최종 입력 대기 후120프레임까지 확인했습니다.
    제작진 진입F19064 → 끝 카드F25240 →
    입력 대기F25576 → 최종F25696입니다.
    진입에는 원작 LEVEL SKIP과 치트를 사용했고 실제 보스전은 컨트롤러 입력으로 진행했습니다.
    모든 맵을 일반적인 경로로 완주했다는 뜻은 아닙니다.
    
    폰트 수정의 실제 PNG/VRAM 판정은 reports/current/NATIVE_FONTFIX_QA.json,
    전체 배포 판정은 reports/current/RELEASE_RUNTIME_QA.json을 확인하세요.
    최종 상태: PASS_FONT_REPAIR_OFFICIAL_NATIVE_RUNTIME_BOUNDED
    screenshots/에는 이번 수정 ROM의 서로 다른 실제 화면40장(256×224 원본)과
    4열×10행 모음1장이 있습니다. 원본 PNG는 바이트 그대로이며 모음만 표시 크기를 바꿨습니다.
    획 상태를 판단할 때는 개별 원본을1배 또는 정수배 nearest로 확인하세요.
    
    치트 조작
    일반 플레이에서 Select+Start를 약30 NMI 프레임 유지하면 메뉴가 열립니다.
    위/아래: 항목 선택 / 좌·우: 값 변경 / L·R: 페이지 전환 / B: 복귀.
    2쪽의 다음 구간·설정 저장·기본값 복원은 A로 실행합니다.
    변경값을 영구 저장하려면 설정 저장에서 A를 눌러야 합니다.
    Start+Y를 새로 누르면 체력과 시간 능력을 회복합니다.
    특수 차량 단계4/6과 비플레이 전환에서는 메뉴 진입을 막습니다.
    낙사 면역, 모든 게임오버 방지, 즉시 엔딩 기능을 보장하지 않습니다.
    
    번역 범위와 남아 있는 한계
    기존 확인된 텍스트282행과 이미지8종의 한글화를 유지합니다.
    수집 슬롯 기호 SELMA/EXTRA, 회사명·상표·권리 연도 등 보호 요소는 원문을 유지합니다.
    모든 맵의 일반 완주, 실기 호환성, 모든 적·배율·전투 조건은 미확인입니다.
    SELMA page15는 데이터/폰트 검사에 포함되지만 원본 호출 경로는 미확인입니다.
    원작 미국판의 조사된 메뉴·코드 범위에서 문자 패스워드 입력/검증은 N/A입니다.
    브라우저 UI와 실제 다운로드는 미확인이며, 이전 환경의 정책 제한을 우회하지 않았습니다.
    
    과거 증거와 이번 증거
    reports/prior_ALL03 및 reports/historical_ALL04는 해당 당시 ROM 해시를 그대로
    유지한 자료입니다. 이번 실행으로 바꿔 부르지 않았습니다.
    과거 크레딧42행 각각의 가시 픽셀 일치와, 원인 미확인으로 PASS에서 제외한
    추가37캡처의 제한도 그대로 보존합니다. 이전 인트로 추가 실행은 역사적 근거입니다.
    새 실행과 이전판 사이의 정확한 차이는 FONTFIX_TO_ALL04_IDENTITY.json에 있습니다.
    core 생성 당시 pending 안내/QA는 reports/historical/core_creation에 보존했습니다.
    이번 설명서와 PACKAGE_QA의 변경에 맞춰 CORE_FILE_HASHES.json을 갱신했고,
    FINAL_RELEASE_MANIFEST.json 및 SHA256SUMS.txt도 최종 파일과 함께 맞췄습니다.
    
    도구와 라이선스
    tools/rebuild/에는 변경 소스와 기존 빌드 소스·폰트·어셈블러·압축/패치 도구를 제공합니다.
    전체 프로젝트 재현은 함께 보관되는 복구 체크포인트의 추출·번역 자산과 원본이 필요합니다.
    이 배포 ZIP만으로 원본 게임을 추출하거나 전체 개발 프로젝트가 만들어지는 것은 아닙니다.
    일반 실행/패치 적용에는 재현 소스를 실행할 필요가 없습니다. 폰트·도구 라이선스는 licenses/입니다.
    
    SHA-256
    원본: fa7e2b40093f0cc7233cc77e95bbbea2144c8183dec10446590396fffd7cda37
    결과: e1ce6e376c295336f43b4cc3b2d1ca2957f203063f53bc3a3f3558e15fc930a2
    패치: e43b4442614c0bb1a8a004b109f6bf14dedf861fcabed5d47599ad10c6d7448c
    SHA256SUMS.txt는 자신을 제외한 모든 파일을 기록합니다.
    FINAL_RELEASE_MANIFEST.json은 순환 해시를 피하도록 자신과 SHA256SUMS를 제외합니다.

### 다운로드

| 종류 | 파일 | 크기 |
| --- | --- | --- |
| 배포문서 | [(타임트랙스 KR v1.0A\_01) Time Trax (USA) 배포문서.txt](https://github.com/grenholic/kr-patches/raw/refs/heads/main/patch-library/games/sfc-1917bad2/versions/v1.0A/files/%28%ED%83%80%EC%9E%84%ED%8A%B8%EB%9E%99%EC%8A%A4%20KR%20v1.0A_01%29%20Time%20Trax%20%28USA%29%20%EB%B0%B0%ED%8F%AC%EB%AC%B8%EC%84%9C.txt) | 5.7 KiB |
| 스크린샷 | [(타임트랙스 KR v1.0A\_01) Time Trax (USA) 스샷\_02.png](https://github.com/grenholic/kr-patches/raw/refs/heads/main/patch-library/games/sfc-1917bad2/versions/v1.0A/files/%28%ED%83%80%EC%9E%84%ED%8A%B8%EB%9E%99%EC%8A%A4%20KR%20v1.0A_01%29%20Time%20Trax%20%28USA%29%20%EC%8A%A4%EC%83%B7_02.png) | 985.3 KiB |
| 패치 | [(타임트랙스 KR v1.0A\_01) Time Trax (USA).xdelta](https://github.com/grenholic/kr-patches/raw/refs/heads/main/patch-library/games/sfc-1917bad2/versions/v1.0A/files/%28%ED%83%80%EC%9E%84%ED%8A%B8%EB%9E%99%EC%8A%A4%20KR%20v1.0A_01%29%20Time%20Trax%20%28USA%29.xdelta) | 48.8 KiB |
| HTML 패처 | [(타임트랙스 KR v1.0A\_01) Time Trax (USA) 패처.html](https://github.com/grenholic/kr-patches/raw/refs/heads/main/patch-library/games/sfc-1917bad2/versions/v1.0A/files/%28%ED%83%80%EC%9E%84%ED%8A%B8%EB%9E%99%EC%8A%A4%20KR%20v1.0A_01%29%20Time%20Trax%20%28USA%29%20%ED%8C%A8%EC%B2%98.html) | 23.5 KiB |
| 스크린샷 | [(타임트랙스 KR v1.0A\_01) Time Trax (USA) 스샷\_05.png](https://github.com/grenholic/kr-patches/raw/refs/heads/main/patch-library/games/sfc-1917bad2/versions/v1.0A/files/%28%ED%83%80%EC%9E%84%ED%8A%B8%EB%9E%99%EC%8A%A4%20KR%20v1.0A_01%29%20Time%20Trax%20%28USA%29%20%EC%8A%A4%EC%83%B7_05.png) | 3.8 MiB |
| 스크린샷 | [(타임트랙스 KR v1.0A\_01) Time Trax (USA) 스샷\_04.png](https://github.com/grenholic/kr-patches/raw/refs/heads/main/patch-library/games/sfc-1917bad2/versions/v1.0A/files/%28%ED%83%80%EC%9E%84%ED%8A%B8%EB%9E%99%EC%8A%A4%20KR%20v1.0A_01%29%20Time%20Trax%20%28USA%29%20%EC%8A%A4%EC%83%B7_04.png) | 1.6 MiB |
| 스크린샷 | [(타임트랙스 KR v1.0A\_01) Time Trax (USA) 스샷\_03.png](https://github.com/grenholic/kr-patches/raw/refs/heads/main/patch-library/games/sfc-1917bad2/versions/v1.0A/files/%28%ED%83%80%EC%9E%84%ED%8A%B8%EB%9E%99%EC%8A%A4%20KR%20v1.0A_01%29%20Time%20Trax%20%28USA%29%20%EC%8A%A4%EC%83%B7_03.png) | 1.3 MiB |
| 스크린샷 | [(타임트랙스 KR v1.0A\_01) Time Trax (USA) 스샷\_01.png](https://github.com/grenholic/kr-patches/raw/refs/heads/main/patch-library/games/sfc-1917bad2/versions/v1.0A/files/%28%ED%83%80%EC%9E%84%ED%8A%B8%EB%9E%99%EC%8A%A4%20KR%20v1.0A_01%29%20Time%20Trax%20%28USA%29%20%EC%8A%A4%EC%83%B7_01.png) | 3.2 MiB |

### 스크린샷

#### 스크린샷 1

![스크린샷 1](versions/v1.0A/files/%28%ED%83%80%EC%9E%84%ED%8A%B8%EB%9E%99%EC%8A%A4%20KR%20v1.0A_01%29%20Time%20Trax%20%28USA%29%20%EC%8A%A4%EC%83%B7_01.png)

#### 스크린샷 2

![스크린샷 2](versions/v1.0A/files/%28%ED%83%80%EC%9E%84%ED%8A%B8%EB%9E%99%EC%8A%A4%20KR%20v1.0A_01%29%20Time%20Trax%20%28USA%29%20%EC%8A%A4%EC%83%B7_02.png)

#### 스크린샷 3

![스크린샷 3](versions/v1.0A/files/%28%ED%83%80%EC%9E%84%ED%8A%B8%EB%9E%99%EC%8A%A4%20KR%20v1.0A_01%29%20Time%20Trax%20%28USA%29%20%EC%8A%A4%EC%83%B7_03.png)

#### 스크린샷 4

![스크린샷 4](versions/v1.0A/files/%28%ED%83%80%EC%9E%84%ED%8A%B8%EB%9E%99%EC%8A%A4%20KR%20v1.0A_01%29%20Time%20Trax%20%28USA%29%20%EC%8A%A4%EC%83%B7_04.png)

#### 스크린샷 5

![스크린샷 5](versions/v1.0A/files/%28%ED%83%80%EC%9E%84%ED%8A%B8%EB%9E%99%EC%8A%A4%20KR%20v1.0A_01%29%20Time%20Trax%20%28USA%29%20%EC%8A%A4%EC%83%B7_05.png)


---

이 글은 한글패치 보관소에서 생성했습니다.
