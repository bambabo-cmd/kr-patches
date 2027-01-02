# 인디아나존스

> **검수 제보 안내**  
> 오류나 어색한 문장을 찾으셨다면 [한글패치 검수자료 작성도구](https://bambabo-cmd.github.io/kr-patches/qa/)로 작성해서 보내 주세요.

**기종:** SFC · **최신:** v1.0

![플레이 화면 미리보기](versions/v1.0/preview/scroll-preview.gif)

[40장 모아보기 · 4×10](versions/v1.0/preview/contact-sheet-4x10.png)

[전체 작품 목록](../../README.md)

## 버전 기록

| 버전 | 배포일 | 파일 수 | 전후 비교 |
| --- | --- | --- | --- |
| v1.0 | 2026-11-28 | 8 | — |

## v1.0

**배포일:** 2026-11-28

### 배포 내용

    [패치별 적용 대상]
    files/(인디아나 존스 KR v1.0_01) Indiana Jones' Greatest Adventures (USA).xdelta   →   일반판(파일명 기준)
    files/(인디아나 존스 KR v1.0_01) Indiana Jones' Greatest Adventures (USA) 패처.html   →   일반판(파일명 기준)
    [/적용 대상]
    
    인디아나 존스 최고의 모험 — 한국어 패치
    작업: 261127_인디아나존스_01
    대상: Indiana Jones' Greatest Adventures (USA), 헤더 없는 원본 2MiB
    
    1. 실행과 패치
    
    함께 제공한 261127_IndianaJones_KO_02.sfc을 SFC/SNES 에뮬레이터에서 실행하면 됩니다.
    원본에서 직접 만들려면 IndianaJones_KO_Patcher.html을 웹 브라우저로 열고,
    원본 ROM과 261127_IndianaJones_KO_02.xdelta을 선택한 뒤 패치를 적용하세요.
    HTML 패처는 외부 서버 연결 없이 파일을 처리하며 원본·패치·결과 해시를 검사합니다.
    패치 파일만 필요한 경우 일반 xdelta3 적용기도 사용할 수 있습니다.
    
    원본 SHA256:
    cf611b40f9570e8fcfdc21db623965da62561e8ca82ded59e432ba6fb0bfb562
    결과 SHA256:
    91f4f1b843c570ddefaabfd6e19bcea341dd652fb343595137d07a1ab09c30c7
    결과 크기: 4,194,304바이트 / SRAM: 32,768바이트
    
    2. 한국어 적용 범위
    
    - 메뉴, 난이도, 음악명, 28개 구간명, 8개 조작 유형, 암호 안내, 제작진과
      엔딩 문구 등 원문 표의 171개 항목.
    - 별도 그림으로 저장된 영화 장면 자막 68개.
    - 제목, 세 영화의 제목, 준비 표시, 법률 안내, 지명 18개,
      게임 종료·이어하기·선택지·점수·지도 암호 표시 등 일반 그림 36개.
    - 새 치트 메뉴, 원작 그림 암호 목록과 저장 안내.
    
    게임 그림은 원래 화면 크기·팔레트·보호 영역을 유지하여 직접 픽셀 편집했습니다.
    회사명과 상표, 법률 문구의 연도, 점수·숫자·암호 기호·물리 버튼명은 보존합니다.
    작은 본문과 메뉴에는 Galmuri7 8px를 사용했습니다. 제목은 원래 기울기와
    색상을 유지한 픽셀 글자이며 자세한 글꼴·타일 기록은 translation과 reports에 있습니다.
    
    3. 치트 메뉴
    
    실제 플레이 중 또는 원래 암호 입력 화면에서 SELECT + START를 약 0.5초
    누르고 있으면 열립니다. 전환·사망·시연 중에는 열리지 않습니다.
    
    위/아래: 항목 선택
    왼쪽/오른쪽: 값 변경 또는 암호 선택
    L/R: 페이지 변경
    A: 선택한 동작 실행
    B: 닫기
    
    1쪽 — 공격력, 방어력, 체력 고정, 잔기 무제한, 폭탄 무제한
    공격력과 방어력은 1, 2, 3, 4, 5, 10, 20, 30배 중에서 선택합니다.
    방어력은 원작의 정수 체력 단위에 맞춰 누적 피격을 계산합니다.
    폭탄 무제한은 보유한 폭탄의 소비를 막습니다.
    
    2쪽 — 체력 회복, 암호 목록, 설정 저장, 기본값 복원
    플레이 중 START + Y로도 현재 체력을 회복할 수 있습니다.
    기본값 복원은 치트 설정을 초기화하며 등록한 암호 목록은 유지합니다.
    
    3쪽 — 등록한 암호 목록
    원래 암호 화면에서 A를 누르면 선택한 네 기호가 자동 입력되고 메뉴가 닫힙니다.
    그다음 원작의 확인 버튼으로 진행하세요. 원래 수동 입력도 그대로 사용할 수 있습니다.
    SELECT를 누르면 현재 설정과 등록한 암호 목록을 명시적으로 저장합니다.
    
    4. 저장과 원작 암호
    
    설정을 바꾸거나 암호를 확인한 뒤에는 2쪽의 ‘설정 저장’ 또는 3쪽의 SELECT로
    저장하세요. 에뮬레이터를 정상 종료하고 배터리 저장 파일을 함께 보관하세요.
    이 저장은 치트 설정과 등록한 암호 목록을 보관합니다. 진행 위치는 원작 암호로 이어갑니다.
    
    암호는 원작에 실제 표시되거나 원래 입력창에 정상 암호 조합을 입력할 때 등록됩니다.
    처음에는 목록이 비어 있습니다. 실제 기호 그림을 포함한 정상 진행 암호 30개는
    guides/261127_IndianaJones_Password_Guide_01.html에서 난이도별로 확인할 수 있습니다.
    이 안내 파일도 오프라인에서 열리며 검색·인쇄·TSV 내려받기를 지원합니다.
    
    5. 포함 파일과 검증 범위
    
    ROM / 원본 기준 xdelta / 오프라인 HTML 패처 / 실제 기호 암호 안내 /
    번역표와 용어집 / 글꼴·그림 기록 / 제작 코드 / 실제 실행 PNG 40장 /
    가로 1920px, 4열×10행 합본 / 검사 기록과 라이선스.
    
    screenshots의 개별 PNG는 실제 실행에서 얻은 원본 바이트를 보존합니다.
    합본만 원래 비율을 유지해 확대·배치했습니다.
    
    실제 검증은 공식 MesenCE 2.2.1 코어에서 이 결과 ROM을 실행한 기록에 근거합니다.
    메뉴, 암호, 치트, 저장과 관측한 장면의 구체 범위는
    reports/current/RELEASE_RUNTIME_QA.json에 기록되어 있습니다.
    모든 구간의 일반 플레이 완주 또는 실물 하드웨어 호환성 전체를 검증한 것은 아닙니다.
    HTML 내부의 정확한 디코더와 xdelta 재적용 결과는 결과 ROM과 일치하며,
    브라우저 버튼 동작 자체는 별도로 검증하지 않았습니다.

### 다운로드

| 종류 | 파일 | 크기 |
| --- | --- | --- |
| 배포문서 | [(인디아나 존스 KR v1.0\_01) Indiana Jones' Greatest Adventures (USA) 배포문서.txt](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-a120a13a/versions/v1.0/files/%28%EC%9D%B8%EB%94%94%EC%95%84%EB%82%98%20%EC%A1%B4%EC%8A%A4%20KR%20v1.0_01%29%20Indiana%20Jones%27%20Greatest%20Adventures%20%28USA%29%20%EB%B0%B0%ED%8F%AC%EB%AC%B8%EC%84%9C.txt) | 4.7 KiB |
| 스크린샷 | [(인디아나 존스 KR v1.0\_01) Indiana Jones' Greatest Adventures (USA) 스샷\_01.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-a120a13a/versions/v1.0/files/%28%EC%9D%B8%EB%94%94%EC%95%84%EB%82%98%20%EC%A1%B4%EC%8A%A4%20KR%20v1.0_01%29%20Indiana%20Jones%27%20Greatest%20Adventures%20%28USA%29%20%EC%8A%A4%EC%83%B7_01.png) | 929.3 KiB |
| 패치 | [(인디아나 존스 KR v1.0\_01) Indiana Jones' Greatest Adventures (USA).xdelta](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-a120a13a/versions/v1.0/files/%28%EC%9D%B8%EB%94%94%EC%95%84%EB%82%98%20%EC%A1%B4%EC%8A%A4%20KR%20v1.0_01%29%20Indiana%20Jones%27%20Greatest%20Adventures%20%28USA%29.xdelta) | 64.0 KiB |
| HTML 패처 | [(인디아나 존스 KR v1.0\_01) Indiana Jones' Greatest Adventures (USA) 패처.html](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-a120a13a/versions/v1.0/files/%28%EC%9D%B8%EB%94%94%EC%95%84%EB%82%98%20%EC%A1%B4%EC%8A%A4%20KR%20v1.0_01%29%20Indiana%20Jones%27%20Greatest%20Adventures%20%28USA%29%20%ED%8C%A8%EC%B2%98.html) | 23.5 KiB |
| 스크린샷 | [(인디아나 존스 KR v1.0\_01) Indiana Jones' Greatest Adventures (USA) 스샷\_05.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-a120a13a/versions/v1.0/files/%28%EC%9D%B8%EB%94%94%EC%95%84%EB%82%98%20%EC%A1%B4%EC%8A%A4%20KR%20v1.0_01%29%20Indiana%20Jones%27%20Greatest%20Adventures%20%28USA%29%20%EC%8A%A4%EC%83%B7_05.png) | 1.6 MiB |
| 스크린샷 | [(인디아나 존스 KR v1.0\_01) Indiana Jones' Greatest Adventures (USA) 스샷\_04.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-a120a13a/versions/v1.0/files/%28%EC%9D%B8%EB%94%94%EC%95%84%EB%82%98%20%EC%A1%B4%EC%8A%A4%20KR%20v1.0_01%29%20Indiana%20Jones%27%20Greatest%20Adventures%20%28USA%29%20%EC%8A%A4%EC%83%B7_04.png) | 1.3 MiB |
| 스크린샷 | [(인디아나 존스 KR v1.0\_01) Indiana Jones' Greatest Adventures (USA) 스샷\_03.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-a120a13a/versions/v1.0/files/%28%EC%9D%B8%EB%94%94%EC%95%84%EB%82%98%20%EC%A1%B4%EC%8A%A4%20KR%20v1.0_01%29%20Indiana%20Jones%27%20Greatest%20Adventures%20%28USA%29%20%EC%8A%A4%EC%83%B7_03.png) | 1.5 MiB |
| 스크린샷 | [(인디아나 존스 KR v1.0\_01) Indiana Jones' Greatest Adventures (USA) 스샷\_02.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-a120a13a/versions/v1.0/files/%28%EC%9D%B8%EB%94%94%EC%95%84%EB%82%98%20%EC%A1%B4%EC%8A%A4%20KR%20v1.0_01%29%20Indiana%20Jones%27%20Greatest%20Adventures%20%28USA%29%20%EC%8A%A4%EC%83%B7_02.png) | 1.8 MiB |

### 스크린샷

#### 스크린샷 1

![스크린샷 1](versions/v1.0/files/%28%EC%9D%B8%EB%94%94%EC%95%84%EB%82%98%20%EC%A1%B4%EC%8A%A4%20KR%20v1.0_01%29%20Indiana%20Jones%27%20Greatest%20Adventures%20%28USA%29%20%EC%8A%A4%EC%83%B7_01.png)

#### 스크린샷 2

![스크린샷 2](versions/v1.0/files/%28%EC%9D%B8%EB%94%94%EC%95%84%EB%82%98%20%EC%A1%B4%EC%8A%A4%20KR%20v1.0_01%29%20Indiana%20Jones%27%20Greatest%20Adventures%20%28USA%29%20%EC%8A%A4%EC%83%B7_02.png)

#### 스크린샷 3

![스크린샷 3](versions/v1.0/files/%28%EC%9D%B8%EB%94%94%EC%95%84%EB%82%98%20%EC%A1%B4%EC%8A%A4%20KR%20v1.0_01%29%20Indiana%20Jones%27%20Greatest%20Adventures%20%28USA%29%20%EC%8A%A4%EC%83%B7_03.png)

#### 스크린샷 4

![스크린샷 4](versions/v1.0/files/%28%EC%9D%B8%EB%94%94%EC%95%84%EB%82%98%20%EC%A1%B4%EC%8A%A4%20KR%20v1.0_01%29%20Indiana%20Jones%27%20Greatest%20Adventures%20%28USA%29%20%EC%8A%A4%EC%83%B7_04.png)

#### 스크린샷 5

![스크린샷 5](versions/v1.0/files/%28%EC%9D%B8%EB%94%94%EC%95%84%EB%82%98%20%EC%A1%B4%EC%8A%A4%20KR%20v1.0_01%29%20Indiana%20Jones%27%20Greatest%20Adventures%20%28USA%29%20%EC%8A%A4%EC%83%B7_05.png)


---

이 글은 한글패치 보관소에서 생성했습니다.
