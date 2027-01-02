# 아르고스의 전사

> **검수 제보 안내**  
> 오류나 어색한 문장을 찾으셨다면 [한글패치 검수자료 작성도구](https://bambabo-cmd.github.io/kr-patches/qa/)로 작성해서 보내 주세요.

**기종:** ARC · **최신:** v1.1

![플레이 화면 미리보기](versions/v1.1/preview/scroll-preview.gif)

[40장 모아보기 · 4×10](versions/v1.1/preview/contact-sheet-4x10.png)

[전체 작품 목록](../../README.md)

## 버전 기록

| 버전 | 배포일 | 파일 수 | 전후 비교 |
| --- | --- | --- | --- |
| v1.1 | 2026-11-17 | 12 | — |

## v1.1

**배포일:** 2026-11-17

### 배포 내용

    [패치별 적용 대상]
    files/아르고스의전사_KR_v1.1_02_ARC_261117.xdelta   →   일반판(파일명 기준)
    files/아르고스의전사_KR_v1.1_02_ARC_261117-2.xdelta   →   일반판(파일명 기준)
    files/아르고스의전사_KR_v1.1_02_ARC_261117-3.xdelta   →   일반판(파일명 기준)
    files/아르고스의전사_KR_v1.1_02_ARC_261117-4.xdelta   →   일반판(파일명 기준)
    files/아르고스의전사_KR_v1.1_02_ARC_261117-5.xdelta   →   일반판(파일명 기준)
    files/아르고스의전사_KR_v1.1_02_ARC_261117-6.xdelta   →   일반판(파일명 기준)
    [/적용 대상]
    
    # 아르고스의 전사 · 아케이드 일본판 한글판 v1.1
    
    2026-11-17 · 배포 02 · Tecmo 일본 기판 Japan set 1 · MAME 세트명 `rygarj`
    
    ## 바로 플레이
    
    1. 이 묶음을 폴더 하나에 압축 해제합니다. 그 안의 **`roms/rygarj.zip`이 바로 실행할 한글 롬**입니다. 안쪽 ZIP은 그대로 두세요.
    2. **MAME**에서는 `roms/rygarj.zip`을 롬 폴더에 넣고 `rygarj`를 실행하세요. Windows에서 동봉한 `PLAY_MAME.cmd`를 쓰면 치트 설정 자동 저장도 켜집니다. 실행기는 PATH 또는 이 묶음 옆의 `mame.exe`를 찾습니다. 다른 위치라면 `MAME_EXE`에 실행기 전체 경로를 지정하세요.
    3. **RetroArch / FinalBurn Neo**에서는 원본 `rygarj.zip`을 평소 게임 폴더에 두고, 한글판 `roms/rygarj.zip`을 **`RetroArch/system/fbneo/patched/rygarj.zip`**으로 복사하세요. 코어 옵션에서 **Allow patched romsets**를 켠 뒤 게임 폴더의 원본을 실행하세요. `system` 위치를 바꾼 경우 RetroArch의 시스템 디렉터리를 기준으로 합니다. [FinalBurn Neo 사용 설명](https://docs.libretro.com/library/fbneo/#using-the-patched-folder)
    
    MAME는 수정된 다섯 칩의 CRC가 원본 목록과 다르다고 표시합니다. 배포판 기준값은 `patch/manifest.json`에 있습니다. 첨부 원본과 마찬가지로 칩 18개가 한 세트 안에 들어 있습니다.
    
    ## 모바일 패치
    
    스마트폰에서 [범용 ZIP 롬 패처](https://rom-zip-patcher.bambabo.chatgpt.site/)를 열고 `RygarJ_KO_v1.1_Xdelta.zip`과 일본판 원본 ROM ZIP을 선택하세요. 본인 ChatGPT 계정으로 접속합니다. 해시 파일로 이 묶음의 `patch/original_hashes.txt`를 선택하거나 내용을 붙여넣을 수 있습니다. 패치가 끝나면 `rygarj.zip`을 저장하세요.
    
    ## 원본에 패치
    
    | 가진 파일 | 적용 방법 |
    |---|---|
    | 첨부했던 원본 `rygarj.zip` 그대로 | xdelta3 또는 xdelta UI에서 `아르고스의전사_KR_v1.1_02_ARC_261117.xdelta`와 원본 ZIP을 선택하고, 별도 폴더에 출력 이름 `rygarj.zip`을 지정합니다. |
    | 칩은 같고 ZIP만 다시 압축한 Japan set 1 | Windows에서 원본 ZIP을 `APPLY_PATCH.cmd`에 끌어 놓거나, `python patch/apply.py 원본경로/rygarj.zip patched/rygarj.zip`을 실행합니다. Python 3만 있으면 됩니다. 칩별로 원본을 검사해 처리합니다. |
    | 기판용 EPROM 이미지 | `roms/rygarj.zip` 안에 완성 칩들이 들어 있습니다. 칩별 xdelta는 `patch/chips/`에, 원본과 완성본 CRC32·SHA-256은 `patch/manifest.json`에 있습니다. |
    
    첨부 원본 ZIP의 SHA-256은 `9633f32ed6cb225348682a2e32bd6df32f68ed3af699bb7233be4f4f2cbe3ef9`입니다. 완성된 실행 ZIP의 SHA-256은 `1d4099248ead0f0a576c707ec1cffc675913fbfe39b58e7a40ced0e73abb2a91`입니다. 원본과 출력은 다른 폴더를 사용하세요. ZIP 전체 패치는 영문판·패미컴판·다른 아케이드 세트에 적용되지 않습니다.
    
    ## 기판 버튼과 편의 기능
    
    치트 설정은 플레이 중에 사용합니다. 업라이트 2인용은 같은 조작부를 번갈아 쓰고, 칵테일 2인용은 턴에 맞는 조작부를 씁니다.
    
    | 조작 | 동작 |
    |---|---|
    | **1P 시작 + 1P 점프** | 전투 설정 열기. 점프는 기판 버튼 2입니다. 먼저 점프를 누르고 시작을 눌러도 됩니다. |
    | **1P 시작 + 1P 공격** | 현재 플레이어의 장비와 제한 시간 회복. 공격은 기판 버튼 1입니다. |
    | 설정 중 상·하 / 좌·우 | 항목 선택 / 값 변경. 양 끝에서 순환하며 길게 누르면 한 번만 바뀝니다. |
    | 설정 중 공격 / 점프 | 실행·확정 / 취소·닫기. 라운드 이동에는 확인 창이 한 번 더 나옵니다. |
    | 현재 플레이어가 공격을 누르고 이동 | 설정한 달리기 배율을 적용합니다. 기본은 1.0배입니다. |
    | 이름 입력 중 방향 / 공격 / 점프 | 커서 이동 / 선택 / 한 단계 지우기. ‘완료’에서 등록합니다. 한글·숫자·기호·영문을 섞어 세 글자까지 입력할 수 있습니다. |
    
    2P 턴에도 치트메뉴는 **1P 조작부**에서 엽니다. 회복과 라운드 이동은 현재 플레이어에게 적용됩니다.
    
    | 설정 | 범위와 동작 |
    |---|---|
    | 공격력 | 1·2·3·4·5·10·20·30배. 20배는 적 체력을 1로 만들고 다음 유효타로 처치합니다. 30배는 한 번에 처치합니다. |
    | 방어력 | 1·2·3·4·5·10·20·30배. 한 번 맞으면 쓰러지는 원작에 맞춰 N번째 유효 피격에서 쓰러집니다. 30배는 무적이며 낙사에서도 복귀합니다. |
    | 점수 | 1·2·3·4·5·10·20·30배 |
    | 달리기 | 1.0~2.0배, 0.1배 간격 |
    | 시간 고정 / 라운드 회복 | 각각 켬·끔 |
    | 장비 회복 | 장비·시간을 즉시 회복 |
    | 라운드 이동 | 01~27. 방문한 목적지는 노란색, 나머지는 흰색입니다. 확인하면 점수·잔기·영구 장비를 유지한 채 선택한 라운드 시작점으로 갑니다. |
    
    **설정 저장** — MAME 실행 시 `-autoboot_script toolkit/tools/cheats_mame.lua`를 사용하면 여섯 설정값과 방문 비트가 `nvram/rygarj-ko-settings.dat`에 기록됩니다. 종료 후 재기동 복원을 검증했습니다. FinalBurn Neo에서는 상태 저장·불러오기로 설정과 진행을 복원할 수 있습니다. 공격력 값을 바꾼 뒤 코어를 재기동해 저장 상태를 불러왔을 때 메뉴 화면이 픽셀 단위로 일치했습니다. 원 기판에는 비휘발성 저장 장치가 없어 전원 차단 뒤에는 ROM 기본값으로 시작합니다. 기판용 고정 기본값은 `toolkit/assets/cheat_defaults.json`을 편집해 빌드할 수 있습니다.
    
    원작에는 HP·MP 수치, 경험치, 소지금, 상점 또는 마을·던전 목록이 없습니다. 일반 적 격파는 점수와 격파 수를 올립니다. 아이템은 특정 오브젝트·석상·누적 보상으로 나오며 일부 보상의 내용은 난수로 정해집니다. 일반전 종료 후 일괄 드롭 배수는 적용하지 않았습니다. 필패 전투는 확인되지 않았습니다.
    
    ## 번역 및 검수
    
    - 원본의 UI·표시 문구 35항목, 오프닝·엔딩 2장면, 일본어 타이틀 1장을 확인해 한글화했습니다. 이 범위의 미번역 잔여는 0입니다. 영문 부제 `LEGENDARY WARRIOR`, 상표 `TM`, TECMO 로고·회사명과 이름 입력용 영문은 유지했습니다.
    - 기존 8도트 UI에는 갈무리7, 서사와 큰 안내 문구에는 물마루 Thin의 원래 11×11 도트를 사용했습니다. 오프닝·엔딩은 가로쓰기로 재배치했습니다. UI에서 ‘순위’는 기록표의 등수, ‘계급’은 라운드 정산의 격파 등급입니다. 서사는 일본어판 원문과 대조했습니다.
    - MAME 0.276에서 퀵검수 50회, 27개 라운드의 세 위치 재생, 최종 보스전과 엔딩, 한글 이름의 실제 입력·순위 재표시, 상위·하위까지 50명 순위표를 확인했습니다. 후반 검수에서는 순차 진행 중 저장한 상태와 입력 보조를 사용했습니다. 순위 입력은 원래 등록 루틴에 순위를 지정한 뒤 기판 버튼으로 검사했습니다.
    - 변경한 치트 배경 타일 99개는 243개 일반 플레이 시점에서 참조한 배경 타일과 겹치지 않았습니다. 일반 화면 81쌍은 치트메뉴를 추가하기 전후 픽셀이 일치했습니다. 메뉴 입력 14건, Z80 동작 190건, 27개 목적지별 취소·확인과 보스 직행을 검사했습니다. 직행 전용으로 보스방 스크롤과 석양 장식을 초기화해 순차 진행과 같은 구도를 확인했습니다.
    - 이름 입력과 순위표는 물마루 Thin의 원래 도트에서 뽑은 초성·중성·종성을 한 음절로 조합합니다. ‘한’과 ‘글’은 완성형 원본 글꼴과 모든 픽셀이 일치합니다. 현대 한글 11,172음절을 실제 Z80으로 조합하고 등록했습니다. 두 화면의 팔레트로 22,344개 출력 모양을 대조했으며, 서로 구별되는 음절은 11,172개입니다. ‘한 글’, ‘한글A’, ‘흙읽값’ 등을 포함한 여덟 이름은 방향·공격 버튼으로 입력하고 순위표에서 확인했습니다.
    - 업라이트·칵테일 모두 2인 기동·턴 교대·조작 12개 관측값이 원본과 같았습니다. FinalBurn Neo v1.0.0.03에서도 한국어 타이틀·오프닝·첫 필드를 확인했고, 동일 입력 1,300프레임 동안 출력된 스테레오 음원 1,040,000샘플 쌍이 원본과 같은 해시였습니다.
    - 실물 기판 구동은 확인하지 못했습니다. 총 18개 칩의 용량, CPU·그래픽 뱅크 규격, 클록과 사운드 ROM을 유지했습니다. 변경한 칩은 메인 CPU 5P·5M·5J, 문자 8K, 배경 6B의 다섯 개입니다.
    
    ### 원본 대비 표시 시간
    
    아래 수치는 동일한 기동 입력 또는 동일한 장면 시작 상태에서 해당 표시가 처음 나온 MAME 프레임입니다.
    
    | 측정 시점 | 일본 원본 | 한글판 |
    |---|---:|---:|
    | 기동 후 타이틀 입력 대기 | 378 | 378 |
    | 첫 동전 인식 | 390 | 390 |
    | 첫 플레이어 초기화 | 914 | 914 |
    | 첫 필드에서 제한 시간 첫 감소 | 1,119 | 1,119 |
    | 신전 격파 보너스 / 계급 / 시간 보너스 / 합계 | 334 / 430 / 438 / 446 | 334 / 430 / 438 / 446 |
    | 엔딩 감사 인사 시작 / 제작진 서명 | 1,174 / 1,318 | 1,174 / 1,318 |
    | 순위 1위 / 5위 / 50위 출력 | 3 / 43 / 641 | 3 / 43 / 641 |
    | 이름 입력 준비 | 0 | 3 |
    | 순위표 50칸을 한글로 채운 상태의 1위 / 5위 / 50위 출력 | 3 / 43 / 641 | 4 / 44 / 643 |
    
    `screens/`에 4×10, 가로 1920픽셀 실화면과 각 칸의 원본 PNG가 있습니다. `verification/`에 결과표와 범위, `toolkit/`에 추출·번역·빌드·검사 도구가 있습니다.
    
    원작 및 명칭 참고 자료 · [아케이드 아카이브스 공식 소개](https://www.arcadearchives.com/en/title/aca-003/) · [국내 시리즈 명칭 사용례](https://game.donga.com/13951/) · [MAME 기판 드라이버](https://github.com/mamedev/mame/blob/master/src/mame/tecmo/tecmo.cpp)

### 다운로드

| 종류 | 파일 | 크기 |
| --- | --- | --- |
| 배포문서 | [아르고스의전사\_KR\_v1.1\_02\_ARC\_261117\_배포문서.md](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/arc-82fed928/versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117_%EB%B0%B0%ED%8F%AC%EB%AC%B8%EC%84%9C.md) | 9.9 KiB |
| 패치 | [아르고스의전사\_KR\_v1.1\_02\_ARC\_261117.xdelta](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/arc-82fed928/versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117.xdelta) | 232.4 KiB |
| 패치 | [아르고스의전사\_KR\_v1.1\_02\_ARC\_261117-2.xdelta](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/arc-82fed928/versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117-2.xdelta) | 4.3 KiB |
| 패치 | [아르고스의전사\_KR\_v1.1\_02\_ARC\_261117-3.xdelta](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/arc-82fed928/versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117-3.xdelta) | 231 B |
| 패치 | [아르고스의전사\_KR\_v1.1\_02\_ARC\_261117-4.xdelta](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/arc-82fed928/versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117-4.xdelta) | 2.0 KiB |
| 패치 | [아르고스의전사\_KR\_v1.1\_02\_ARC\_261117-5.xdelta](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/arc-82fed928/versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117-5.xdelta) | 9.0 KiB |
| 패치 | [아르고스의전사\_KR\_v1.1\_02\_ARC\_261117-6.xdelta](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/arc-82fed928/versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117-6.xdelta) | 2.5 KiB |
| 스크린샷 | [아르고스의전사\_KR\_v1.1\_02\_ARC\_261117\_스샷\_05.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/arc-82fed928/versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117_%EC%8A%A4%EC%83%B7_05.png) | 3.8 MiB |
| 스크린샷 | [아르고스의전사\_KR\_v1.1\_02\_ARC\_261117\_스샷\_04.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/arc-82fed928/versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117_%EC%8A%A4%EC%83%B7_04.png) | 3.9 MiB |
| 스크린샷 | [아르고스의전사\_KR\_v1.1\_02\_ARC\_261117\_스샷\_03.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/arc-82fed928/versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117_%EC%8A%A4%EC%83%B7_03.png) | 3.6 MiB |
| 스크린샷 | [아르고스의전사\_KR\_v1.1\_02\_ARC\_261117\_스샷\_02.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/arc-82fed928/versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117_%EC%8A%A4%EC%83%B7_02.png) | 3.0 MiB |
| 스크린샷 | [아르고스의전사\_KR\_v1.1\_02\_ARC\_261117\_스샷\_01.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/arc-82fed928/versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117_%EC%8A%A4%EC%83%B7_01.png) | 3.2 MiB |

### 스크린샷

#### 스크린샷 1

![스크린샷 1](versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117_%EC%8A%A4%EC%83%B7_01.png)

#### 스크린샷 2

![스크린샷 2](versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117_%EC%8A%A4%EC%83%B7_02.png)

#### 스크린샷 3

![스크린샷 3](versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117_%EC%8A%A4%EC%83%B7_03.png)

#### 스크린샷 4

![스크린샷 4](versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117_%EC%8A%A4%EC%83%B7_04.png)

#### 스크린샷 5

![스크린샷 5](versions/v1.1/files/%EC%95%84%EB%A5%B4%EA%B3%A0%EC%8A%A4%EC%9D%98%EC%A0%84%EC%82%AC_KR_v1.1_02_ARC_261117_%EC%8A%A4%EC%83%B7_05.png)


---

이 글은 한글패치 보관소에서 생성했습니다.
