# 스커지 하이브

> **검수 제보 안내**  
> 오류나 어색한 문장을 찾으셨다면 [한글패치 검수자료 작성도구](https://bambabo-cmd.github.io/kr-patches/qa/)로 작성해서 보내 주세요.

**기종:** NDS · **최신:** v0.9.14

![플레이 화면 미리보기](versions/v0.9.14/preview/scroll-preview.gif)

[40장 모아보기 · 4×10](versions/v0.9.14/preview/contact-sheet-4x10.png)

## 게임 소개

Scurge: Hive is an action-adventure video game by Orbital Media released for the Game Boy Advance and Nintendo DS in 2006. Throughout the game, Jenosa Arma will have to battle various forms of the Scurge virus and race against the clock as the parasite slowly takes over Jenosa's body.

| 항목 | 내용 |
| --- | --- |
| 제작연도 | 2006 |
| 제작사 | Orbital Media |
| 장르 | 액션 어드벤처 게임, 메트로배니아 |
| 게임 정보 출처 | [출처](https://en.wikipedia.org/wiki/Scurge%3A_Hive) |

[전체 작품 목록](../../README.md)

## 버전 기록

| 버전 | 배포일 | 파일 수 | 전후 비교 |
| --- | --- | --- | --- |
| v0.9.14 | 2026-10-11 | 7 | — |

## v0.9.14

**배포일:** 2026-10-11

### 배포 내용

    [패치별 적용 대상]
    files/(스커지 하이브 KR v0.9.14_WIP25) Scurge - Hive (USA) (En,Fr,Es).xdelta   →   일반판(파일명 기준)
    [/적용 대상]
    
    스커지 하이브 한국어 개발판 WIP025 / 2026-10-11
    
    수정 내용
    발사체 슬롯40개가 모두 사용 중일 때 실패한 발사마다 스프라이트와 VRAM이 남는 경로를 수정했습니다. 플레이어와 적 모두 슬롯이 없으면 그래픽 자원을 할당하기 전에 원래 실패 결과로 돌아갑니다. 추가 메모리 예약은 없습니다.
    
    파일
    (스커지 하이브 KR v0.9.14_WIP25) Scurge - Hive (USA) (En,Fr,Es).nds : 수정 ROM
    (스커지 하이브 KR v0.9.14_WIP25) Scurge - Hive (USA) (En,Fr,Es).xdelta : 최초 무수정 USA En/Fr/Es 원본 기준 누적 패치
    NDS Scurge_Hive_KO_v0.9.14_wip025_261011.dsv / .srm : WIP024에 연결했던 기존 일반 세이브의 정확한 복사본
    
    원본 SHA256: fb5465e58239f33fd4b6d4d9b78cde0a7439578916e88cebeba2ba68e33cc9af
    수정 ROM SHA256: a2849930f34e265c55bdc9f5c84e2efa6dcaf3821692c286ea33e3e2c77217c6
    이전 한글 ROM 위에 패치하지 않습니다. 원본에 xdelta를 한 번 적용합니다. 재적용 결과가 동봉 ROM과 바이트 단위로 같은 것을 확인했습니다.
    
    세이브
    기존 본인 진행 파일이 있으면 그것을 새 ROM과 같은 이름으로 연결해 사용하세요. 동봉 세이브는 이전 전달본의 연결을 유지하기 위한 파일이며 이번 시험으로 진행도를 바꾸지 않았습니다. 저장된 치트 선택도 유지합니다. 새 저장의 치트 기본값은 정상1배/1발입니다.
    이전 버전의 .dst는 CPU 코드까지 포함하므로 새 ROM 검수에는 일반 .dsv/.srm을 사용하세요. 새 버전에서 만든 상태 파일만 같은 버전에서 이어 쓸 수 있습니다.
    
    검증 범위
    통제 진단에서 포화 발사200회 자원 증가0, 39->40 경계 정상, 기존 회귀9개 통과. 일반3번 세이브로 melonDS DS1.4.0 코어에서 총8349프레임 실행(같은 ROM의 상태 분기 포함), 적9마리 로드·VRAM 여유32바이트 장면 및 발사/이동/메뉴 복구 후 진행 확인.
    이는 RetroArch1.22.2/DS+ 전체 검증이나 검수자가 제보한 극단적 밀집 프리징의 직접 재현은 아닙니다. 확인된 누수를 고친 개발판이며 모든 프리징 해결을 의미하지 않습니다.

### 다운로드

| 종류 | 파일 | 크기 |
| --- | --- | --- |
| 패치 | [(스커지 하이브 KR v0.9.14\_WIP25) Scurge - Hive (USA) (En,Fr,Es).xdelta](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-46624772/versions/v0.9.14/files/%28%EC%8A%A4%EC%BB%A4%EC%A7%80%20%ED%95%98%EC%9D%B4%EB%B8%8C%20KR%20v0.9.14_WIP25%29%20Scurge%20-%20Hive%20%28USA%29%20%28En%2CFr%2CEs%29.xdelta) | 175.4 KiB |
| 배포문서 | [(스커지 하이브 KR v0.9.14\_WIP25) Scurge - Hive (USA) (En,Fr,Es) 배포문서.txt](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-46624772/versions/v0.9.14/files/%28%EC%8A%A4%EC%BB%A4%EC%A7%80%20%ED%95%98%EC%9D%B4%EB%B8%8C%20KR%20v0.9.14_WIP25%29%20Scurge%20-%20Hive%20%28USA%29%20%28En%2CFr%2CEs%29%20%EB%B0%B0%ED%8F%AC%EB%AC%B8%EC%84%9C.txt) | 2.2 KiB |
| 스크린샷 | [(스커지 하이브 KR v0.9.14\_WIP25) Scurge - Hive (USA) (En,Fr,Es) 스샷\_05.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-46624772/versions/v0.9.14/files/%28%EC%8A%A4%EC%BB%A4%EC%A7%80%20%ED%95%98%EC%9D%B4%EB%B8%8C%20KR%20v0.9.14_WIP25%29%20Scurge%20-%20Hive%20%28USA%29%20%28En%2CFr%2CEs%29%20%EC%8A%A4%EC%83%B7_05.png) | 2.1 MiB |
| 스크린샷 | [(스커지 하이브 KR v0.9.14\_WIP25) Scurge - Hive (USA) (En,Fr,Es) 스샷\_04.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-46624772/versions/v0.9.14/files/%28%EC%8A%A4%EC%BB%A4%EC%A7%80%20%ED%95%98%EC%9D%B4%EB%B8%8C%20KR%20v0.9.14_WIP25%29%20Scurge%20-%20Hive%20%28USA%29%20%28En%2CFr%2CEs%29%20%EC%8A%A4%EC%83%B7_04.png) | 1.9 MiB |
| 스크린샷 | [(스커지 하이브 KR v0.9.14\_WIP25) Scurge - Hive (USA) (En,Fr,Es) 스샷\_03.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-46624772/versions/v0.9.14/files/%28%EC%8A%A4%EC%BB%A4%EC%A7%80%20%ED%95%98%EC%9D%B4%EB%B8%8C%20KR%20v0.9.14_WIP25%29%20Scurge%20-%20Hive%20%28USA%29%20%28En%2CFr%2CEs%29%20%EC%8A%A4%EC%83%B7_03.png) | 2.0 MiB |
| 스크린샷 | [(스커지 하이브 KR v0.9.14\_WIP25) Scurge - Hive (USA) (En,Fr,Es) 스샷\_02.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-46624772/versions/v0.9.14/files/%28%EC%8A%A4%EC%BB%A4%EC%A7%80%20%ED%95%98%EC%9D%B4%EB%B8%8C%20KR%20v0.9.14_WIP25%29%20Scurge%20-%20Hive%20%28USA%29%20%28En%2CFr%2CEs%29%20%EC%8A%A4%EC%83%B7_02.png) | 2.2 MiB |
| 스크린샷 | [(스커지 하이브 KR v0.9.14\_WIP25) Scurge - Hive (USA) (En,Fr,Es) 스샷\_01.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-46624772/versions/v0.9.14/files/%28%EC%8A%A4%EC%BB%A4%EC%A7%80%20%ED%95%98%EC%9D%B4%EB%B8%8C%20KR%20v0.9.14_WIP25%29%20Scurge%20-%20Hive%20%28USA%29%20%28En%2CFr%2CEs%29%20%EC%8A%A4%EC%83%B7_01.png) | 1.3 MiB |

### 스크린샷

#### 스크린샷 1

![스크린샷 1](versions/v0.9.14/files/%28%EC%8A%A4%EC%BB%A4%EC%A7%80%20%ED%95%98%EC%9D%B4%EB%B8%8C%20KR%20v0.9.14_WIP25%29%20Scurge%20-%20Hive%20%28USA%29%20%28En%2CFr%2CEs%29%20%EC%8A%A4%EC%83%B7_01.png)

#### 스크린샷 2

![스크린샷 2](versions/v0.9.14/files/%28%EC%8A%A4%EC%BB%A4%EC%A7%80%20%ED%95%98%EC%9D%B4%EB%B8%8C%20KR%20v0.9.14_WIP25%29%20Scurge%20-%20Hive%20%28USA%29%20%28En%2CFr%2CEs%29%20%EC%8A%A4%EC%83%B7_02.png)

#### 스크린샷 3

![스크린샷 3](versions/v0.9.14/files/%28%EC%8A%A4%EC%BB%A4%EC%A7%80%20%ED%95%98%EC%9D%B4%EB%B8%8C%20KR%20v0.9.14_WIP25%29%20Scurge%20-%20Hive%20%28USA%29%20%28En%2CFr%2CEs%29%20%EC%8A%A4%EC%83%B7_03.png)

#### 스크린샷 4

![스크린샷 4](versions/v0.9.14/files/%28%EC%8A%A4%EC%BB%A4%EC%A7%80%20%ED%95%98%EC%9D%B4%EB%B8%8C%20KR%20v0.9.14_WIP25%29%20Scurge%20-%20Hive%20%28USA%29%20%28En%2CFr%2CEs%29%20%EC%8A%A4%EC%83%B7_04.png)

#### 스크린샷 5

![스크린샷 5](versions/v0.9.14/files/%28%EC%8A%A4%EC%BB%A4%EC%A7%80%20%ED%95%98%EC%9D%B4%EB%B8%8C%20KR%20v0.9.14_WIP25%29%20Scurge%20-%20Hive%20%28USA%29%20%28En%2CFr%2CEs%29%20%EC%8A%A4%EC%83%B7_05.png)


---

이 글은 한글패치 보관소에서 생성했습니다.
