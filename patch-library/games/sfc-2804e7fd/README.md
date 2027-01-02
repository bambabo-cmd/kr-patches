# 송 마스터

> **검수 제보 안내**  
> 오류나 어색한 문장을 찾으셨다면 [한글패치 검수자료 작성도구](https://bambabo-cmd.github.io/kr-patches/qa/)로 작성해서 보내 주세요.

**기종:** SFC · **최신:** v0.8.1

![플레이 화면 미리보기](versions/v0.8.1/preview/scroll-preview.gif)

[40장 모아보기 · 4×10](versions/v0.8.1/preview/contact-sheet-4x10.png)

## 게임 소개

『ソングマスター』（SONG MASTER）は、1992年11月27日に、やのまんから発売されたスーパーファミコン用ロールプレイングゲーム。

| 항목 | 내용 |
| --- | --- |
| 제작연도 | 1992 |
| 제작사 | Japan Art Media |
| 장르 | 롤플레잉 게임 (RPG) |
| 게임 정보 출처 | [출처](https://ja.wikipedia.org/wiki/%E3%82%BD%E3%83%B3%E3%82%B0%E3%83%9E%E3%82%B9%E3%82%BF%E3%83%BC) |

[전체 작품 목록](../../README.md)

## 버전 기록

| 버전 | 배포일 | 파일 수 | 전후 비교 |
| --- | --- | --- | --- |
| v0.8.1 | 2026-11-11 | 9 | [비교 1](versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png) · [비교 2](versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90-2.png) |

## v0.8.1

**배포일:** 2026-11-11

### 배포 내용

    [패치별 적용 대상]
    files/(송 마스터 KR v0.8.1_01) Song Master (Japan).xdelta   →   일반판(파일명 기준)
    [/적용 대상]
    
    송 마스터 한글 v0.8.F_261111_10 — 보스전 치트 차단 수정
    
    실행: SFC SongMaster_KO_v0.8.F_261111_10.sfc
    진행 저장: 같은 이름의 .srm을 에뮬레이터의 저장 폴더에 두고 게임 안의 ‘불러오기’로 이어 하세요.
    동봉 저장은 기존 09판과 동일한 손바유 숲 진행(유리19/시온19/엘 란22, 소지금39363)입니다.
    기존 원본 저장과 이전 .090/.oops는 별도로 보존했습니다. 이전 ROM의 전투 중 퀵세이브 호환성은 검증하지 않았습니다.
    
    수정 내용
    ‘반드시 패배해야 하는 이벤트에서만 치트 승리를 막는다’는 요청과 달리, 확인되지 않은 이벤트 전투까지 차단하던 잘못된 허용 목록을 제거했습니다.
    원본 이벤트 전투 32곳의 대사·승패·후속 흐름을 대조했으며 필패로 보호할 대상은 발견되지 않았습니다. 기존판에서 사이클롭스를 포함해 9곳에 적용되던 불필요한 차단을 해제했습니다.
    보스의 변신·HP별 연출이나 동료의 임종 대사를 필패 조건으로 취급하지 않습니다.
    기존 번역 교정, 메뉴, 이름 입력, 게임의 적 능력치·승패·이벤트 처리는 유지했습니다.
    
    전투 중 사용
    SELECT + START: 편의기능 메뉴 열기
    방향키 상하: 항목 선택 / 좌우: 설정 변경 / B: 닫기
    START + Y: 즉시 회복
    공격 배율·HP 1·즉사·방어 배율·무적·전투 후 회복을 보스전에서도 사용할 수 있습니다.
    
    검증
    기존 차단 9곳의 실제 전투 진입과 치트 메뉴, 사이클롭스의 공격 2배·무적·HP 1·즉사·즉시 회복·전투 후 회복을 확인했습니다.
    HP 1과 즉사로 승리한 뒤 후속 대사·원본 사건 완료 플래그·왕궁 복귀까지 확인했습니다.
    전투 검증은 원본 명령과 필요한 등장인물을 준비한 통제된 에뮬레이터 진입에서 수행했습니다. 게임 처음부터 해당 장면까지 자연 진행하거나 전 구간을 실기 플레이한 검증은 아닙니다.
    번역 데이터 불변, 메뉴 회귀, ROM 글꼴/문자열 역검증, 동일 소스 재빌드와 xdelta 재적용 일치를 확인했습니다.
    
    이전 전체 원문 대조표와 교정 변경표도 함께 제공하며, 상세 근거는 ‘수정내역.md’와 ‘검증기록’에 있습니다.
    
    xdelta 적용 원본: 헤더 없는 Song Master (Japan).sfc, 1,048,576바이트
    원본 CRC32: 4FA5FC25
    원본 SHA256: c9775382e46ff3187dc2630ee290a56f75a8a6b75d448ccbf9204d8b50dbb7b4
    최종 ROM SHA256: d9c037d782630cbaacd8bdeaf44d7a4789a4f66cb0c6480833e3e4f51b9a6bff

### 전후 비교

<p>
<a href="versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png"><img src="versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png" width="320" alt="v0.8.1 전후 비교 1" title="(송 마스터 KR v0.8.1_01) Song Master (Japan) 전후비교.png"></a>
<a href="versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90-2.png"><img src="versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90-2.png" width="320" alt="v0.8.1 전후 비교 2" title="(송 마스터 KR v0.8.1_01) Song Master (Japan) 전후비교-2.png"></a>
</p>

### 다운로드

| 종류 | 파일 | 크기 |
| --- | --- | --- |
| 패치 | [(송 마스터 KR v0.8.1\_01) Song Master (Japan).xdelta](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-2804e7fd/versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29.xdelta) | 547.4 KiB |
| 배포문서 | [(송 마스터 KR v0.8.1\_01) Song Master (Japan) 배포문서.txt](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-2804e7fd/versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EB%B0%B0%ED%8F%AC%EB%AC%B8%EC%84%9C.txt) | 2.6 KiB |
| 스크린샷 | [(송 마스터 KR v0.8.1\_01) Song Master (Japan) 스샷\_05.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-2804e7fd/versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%8A%A4%EC%83%B7_05.png) | 1.6 MiB |
| 스크린샷 | [(송 마스터 KR v0.8.1\_01) Song Master (Japan) 스샷\_04.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-2804e7fd/versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%8A%A4%EC%83%B7_04.png) | 1.6 MiB |
| 스크린샷 | [(송 마스터 KR v0.8.1\_01) Song Master (Japan) 스샷\_03.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-2804e7fd/versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%8A%A4%EC%83%B7_03.png) | 1.3 MiB |
| 스크린샷 | [(송 마스터 KR v0.8.1\_01) Song Master (Japan) 스샷\_02.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-2804e7fd/versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%8A%A4%EC%83%B7_02.png) | 1.3 MiB |
| 스크린샷 | [(송 마스터 KR v0.8.1\_01) Song Master (Japan) 스샷\_01.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-2804e7fd/versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%8A%A4%EC%83%B7_01.png) | 5.9 MiB |

### 스크린샷

#### 스크린샷 1

![스크린샷 1](versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%8A%A4%EC%83%B7_01.png)

#### 스크린샷 2

![스크린샷 2](versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%8A%A4%EC%83%B7_02.png)

#### 스크린샷 3

![스크린샷 3](versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%8A%A4%EC%83%B7_03.png)

#### 스크린샷 4

![스크린샷 4](versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%8A%A4%EC%83%B7_04.png)

#### 스크린샷 5

![스크린샷 5](versions/v0.8.1/files/%28%EC%86%A1%20%EB%A7%88%EC%8A%A4%ED%84%B0%20KR%20v0.8.1_01%29%20Song%20Master%20%28Japan%29%20%EC%8A%A4%EC%83%B7_05.png)


---

이 글은 한글패치 보관소에서 생성했습니다.
