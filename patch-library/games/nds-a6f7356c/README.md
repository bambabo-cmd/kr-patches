# 무한항로

> **검수 제보 안내**  
> 오류나 어색한 문장을 찾으셨다면 [한글패치 검수자료 작성도구](https://bambabo-cmd.github.io/kr-patches/qa/)로 작성해서 보내 주세요.

**기종:** NDS · **최신:** v0.9.3E

![플레이 화면 미리보기](versions/v0.9.3E/preview/scroll-preview.gif)

[40장 모아보기 · 4×10](versions/v0.9.3E/preview/contact-sheet-4x10.png)

## 게임 소개

2009년에 나온 닌텐도 DS용 RPG입니다. 우주를 꿈꾸는 소년 유리가 함선을 설계하고 승무원을 모아 은하를 여행합니다. 소년편과 10년 뒤의 청년편으로 이어지는 긴 이야기, 부품을 골라 채우는 함선 설계가 특징입니다.

| 항목 | 내용 |
| --- | --- |
| 제작연도 | 2009 |
| 제작사 | 플래티넘, Nude Maker |
| 장르 | RPG |
| 게임 정보 출처 | [출처](https://www.wikidata.org/wiki/Q2619957) |

[전체 작품 목록](../../README.md)

## 버전 기록

| 버전 | 배포일 | 파일 수 | 전후 비교 |
| --- | --- | --- | --- |
| v0.9.3E | 2026-12-30 | 9 | [비교 1](versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230_%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png) |

## v0.9.3E

**배포일:** 2026-12-30

### 배포 내용

    [패치별 적용 대상]
    files/무한항로_KR_v0.9.3E_01_NDS_261230.xdelta   →   일반판(파일명 기준)
    files/무한항로_KR_v0.9.3E_01_NDS_261230_패처.html   →   일반판(파일명 기준)
    [/적용 대상]
    
    *출처 또는 저작자의 동의 없이 해당 파일을 공유하거나, 링크 추출 등의 개인적인 공유 행위를 금합니다. 
    *패치 방법 등의 패치 관련 문의는 해당 출처를 통해 문의 바랍니다. 
    
    아래 작업 양식을 확인하고 올바른 게시판을 선택해주세요. 
    
    1. 작업에 AI를 사용하고, 각종 수정 및 검수를 직접 진행하셨나요? → [회원 한글화 소식] 
    2. 작업에 AI를 온전히 사용하셨나요? → [회원 AI 한글화 소식] 
    
    게임명 :  무한항로
    제작자 :  동글이아빠
    플랫폼 :  NDS
    장르 :  RPG
    패치버전 :  0.9.3E
    
    원본롬 정보(일본어)
    용량   : 268,435,456 바이트 (256.00 MB)
    MD5    : 57013621801AA29CE4179BDD69B15B35
    CRC32  : 6F65A386
    
    내용 :
    2009년에 나온 닌텐도 DS용 RPG입니다. 우주를 꿈꾸는 소년 유리가 함선을 설계하고 승무원을 모아 은하를 여행합니다. 소년편과 10년 뒤의 청년편으로 이어지는 긴 이야기, 부품을 골라 채우는 함선 설계가 특징입니다.
    
    달라진 점
    - 대사, 메뉴, 함선과 승무원 정보, 도움말, 타이틀 로고, 엔딩 노래 자막을 한글로 바꿨습니다. "Battle Result", "Level Up", "Exit", "Game Over"와 스태프롤의 이름은 영어 그대로입니다.
    - 항해 지원 메뉴
      항해 지원 : 함대 내구도 회복, 행동력 충전, 소지금 +10,000, 명성 +100
      자동 설정 : 대사 넘김, 항로 이동, 행동력 유지, 소지금 최대
      길잡이 : 현재 목표, 초반 운송 의뢰의 배달처, 전투 요령
      전투 설정 : 공격 배율, 방어 배율, 전투 표시(피격, 데미지)
    - 전투 표시만 처음부터 켜져 있고 배율은 1, 나머지는 꺼져 있습니다. 설정은 게임에서 저장할 때 함께 기록됩니다.
    - HTML 패처에 일본판 원본(.nds, .zip, .7z)을 넣으면 한글판이 저장됩니다. 다른 버전에서 만든 세이브스테이트는 쓰지 마세요.
    
    원작 이용자가 지적한 불편과 대응
    - 대화를 놓치면 다음 목적지를 알기 어려움 → 길잡이에서 현재 목표와 배달처 표시
    - 전투 명령의 상성과 사거리가 낯섦 → 전투 설명을 고쳐 쓰고 길잡이에 전투 요령 추가
    - 함선 구입과 편성 순서를 알기 어려움 → 실제 버튼 이름에 맞춘 안내
    - 항로마다 가속, 대화마다 A를 눌러야 함 → 항로 이동, 대사 넘김(둘 다 기본 꺼짐)
    
    편의기능 SELECT+START
    즉시 회복 START+Y
    
    
    __________________________________________________________
    
    v0.9.3E_261230
    
    __________________________________________________________
    
    v0.9.3E_261230 : 행동력 유지를 켜면 기뢰 이벤트 전투가 끝나지 않던 문제 수정, 큰 보스에게 공격 배율이 듣지 않던 문제 수정, 방어 30배가 함재기·기뢰·위험 구역·운석·백병전 피해도 막도록 수정, 불러오기와 저장 칸의 끊긴 테두리 수정
    v0.93d7_261215 : 이전 배포본

### 전후 비교

<p>
<a href="versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230_%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png"><img src="versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230_%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png" width="320" alt="v0.9.3E 전후 비교 1" title="무한항로_KR_v0.9.3E_01_NDS_261230_전후비교.png"></a>
</p>

### 다운로드

| 종류 | 파일 | 크기 |
| --- | --- | --- |
| 패치 | [무한항로\_KR\_v0.9.3E\_01\_NDS\_261230.xdelta](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-a6f7356c/versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230.xdelta) | 6.2 MiB |
| 배포문서 | [무한항로\_KR\_v0.9.3E\_01\_NDS\_261230\_배포문서.txt](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-a6f7356c/versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230_%EB%B0%B0%ED%8F%AC%EB%AC%B8%EC%84%9C.txt) | 2.9 KiB |
| 스크린샷 | [무한항로\_KR\_v0.9.3E\_01\_NDS\_261230\_스샷\_01\_000-020.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-a6f7356c/versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230_%EC%8A%A4%EC%83%B7_01_000-020.png) | 1.2 MiB |
| 스크린샷 | [무한항로\_KR\_v0.9.3E\_01\_NDS\_261230\_스샷\_02\_020-040.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-a6f7356c/versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230_%EC%8A%A4%EC%83%B7_02_020-040.png) | 1.1 MiB |
| 스크린샷 | [무한항로\_KR\_v0.9.3E\_01\_NDS\_261230\_스샷\_03\_040-060.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-a6f7356c/versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230_%EC%8A%A4%EC%83%B7_03_040-060.png) | 1.1 MiB |
| 스크린샷 | [무한항로\_KR\_v0.9.3E\_01\_NDS\_261230\_스샷\_04\_060-080.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-a6f7356c/versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230_%EC%8A%A4%EC%83%B7_04_060-080.png) | 1.1 MiB |
| 스크린샷 | [무한항로\_KR\_v0.9.3E\_01\_NDS\_261230\_스샷\_05\_080-100.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-a6f7356c/versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230_%EC%8A%A4%EC%83%B7_05_080-100.png) | 1.4 MiB |
| HTML 패처 | [무한항로\_KR\_v0.9.3E\_01\_NDS\_261230\_패처.html](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-a6f7356c/versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230_%ED%8C%A8%EC%B2%98.html) | 8.4 MiB |

### 스크린샷

#### 스크린샷 1

![스크린샷 1](versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230_%EC%8A%A4%EC%83%B7_01_000-020.png)

#### 스크린샷 2

![스크린샷 2](versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230_%EC%8A%A4%EC%83%B7_02_020-040.png)

#### 스크린샷 3

![스크린샷 3](versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230_%EC%8A%A4%EC%83%B7_03_040-060.png)

#### 스크린샷 4

![스크린샷 4](versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230_%EC%8A%A4%EC%83%B7_04_060-080.png)

#### 스크린샷 5

![스크린샷 5](versions/v0.9.3E/files/%EB%AC%B4%ED%95%9C%ED%95%AD%EB%A1%9C_KR_v0.9.3E_01_NDS_261230_%EC%8A%A4%EC%83%B7_05_080-100.png)


---

이 글은 한글패치 보관소에서 생성했습니다.
