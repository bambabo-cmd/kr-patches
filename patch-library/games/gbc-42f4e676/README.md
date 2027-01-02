# 레드아리마 DX

> **검수 제보 안내**  
> 오류나 어색한 문장을 찾으셨다면 [한글패치 검수자료 작성도구](https://bambabo-cmd.github.io/kr-patches/qa/)로 작성해서 보내 주세요.

**기종:** GBC · **최신:** v0.8.5

![플레이 화면 미리보기](versions/v0.8.5/preview/scroll-preview.gif)

[40장 모아보기 · 4×10](versions/v0.8.5/preview/contact-sheet-4x10.png)

[전체 작품 목록](../../README.md)

## 버전 기록

| 버전 | 배포일 | 파일 수 | 전후 비교 |
| --- | --- | --- | --- |
| v0.8.5 | 2026-12-26 | 9 | [비교 1](versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png) |

## v0.8.5

**배포일:** 2026-12-26

### 배포 내용

    [패치별 적용 대상]
    files/(레드아리마 KR v0.8.5_01) Red Arremer - Makaimura Gaiden (Japan).xdelta   →   일반판(파일명 기준)
    files/(레드아리마 KR v0.8.5_01) Red Arremer - Makaimura Gaiden (Japan) 패처.html   →   일반판(파일명 기준)
    [/적용 대상]
    
    GB 마계촌 외전 — 한글 DX v1.1.2 기능 안내
    
    Select+Start: 편의 설정 / Select: 페이지 / 상하: 항목 / 좌우: 값 / A: 실행 / B: 취소·닫기
    Start+B: 회복(기본 켬). 설정은 자동으로 저장됩니다.
    
    1/1 공격 배수 | 기본 1배
    1·2·3·4·5·10·20·30. 원래 유효 피격에 적용. 20은 HP1을 남기고 다음 유효타에 처치,30은 원래 적 최대HP 이상의 피해. 속성/원래 피격 가능 판정 유지.
    
    1/2 방어 배수 | 기본 1배
    1·2·3·4·5·10·20은 올림 나눗셈(최소1),30은 HP 피해0. 낙하/치명 지형에서도 안전 위치 복귀. 안전한 지점이 없으면 해당 구역 입구에서 재개.
    
    1/3 영혼 배수 | 기본 1배
    획득한 영혼을 1·2·3·4·5·10·20·30배, 99에서 포화. 필드·보스 생성 영혼과 대사·보물상자의 영혼 보상 모두 적용. 구매 비용은 원래 금액 그대로 차감.
    
    1/4 비행 무제한 | 기본 끔
    원래 비행 게이지 최대치 유지.
    
    1/5 목숨 무제한 | 기본 끔
    목숨9 유지.
    
    1/6 영혼 무제한 | 기본 끔
    소지 영혼99 유지.
    
    1/7 피해 표시 | 기본 켬
    원래 OAM에 갈무리7 숫자를 잠시 표시. 실제 회복은 초록.
    
    2/1 대사 속도 | 기본 1.0배
    1.0~2.0,0.1 간격. 글자를 새로 표시한 대기만 조절. 메뉴 열기/창 지우기 시간은 원래 경로 유지.
    
    2/2 전투 속도 | 기본 1.0배
    1.0~2.0배, 0.1 간격. 원래 적·투사체 AI와 공격 대기 조절. 추가 갱신 전에 좌표·가시성을 갱신하여 첫 발사체를 보존. 입력·음악·메뉴는 별도 프레임 유지.
    
    2/3 이동 속도 | 기본 1.0배
    1.0~2.0배, 0.1 간격. 액션 구간은 수평 속도 조절, 마을·월드맵은 원래 16픽셀 보폭·타이머·충돌을 함께 갱신. NPC·화면 좌표와 카메라를 동기화. 점프·낙하·호버의 수직 물리는 유지.
    
    2/4 효과 외침 | 기본 켬
    공격/피격에 갈무리7 짧은 기합과 반응을 주변에 표시. 외침과 위치는 전용 난수로 선택.
    
    2/5 회복 단축키 | 기본 켬
    Start+B로 생존 중 체력/비행 게이지 회복.
    
    2/6 전투후 회복 | 기본 끔
    정상 액션 구간 종료 직후 체력/비행 회복. 월드맵 경유와 보스09/0A 직접 전환을 모두 지원. 사망 종료에는 적용하지 않음.
    
    2/7 진행 저장 | 기본 실행 대기
    확인창 후 원래 숫자 암호 형식과 추가 자원을SRAM에 기록. 현재 구역의 시작점에서 재개.
    
    3/1 B 대시 | 기본 1.0배
    1.0~2.0배, 0.1 간격. B를 누르면 이동 속도와 B대시 중 높은 값 적용, 최대 2.0배. B대시>1.0에서는 지상 공격 중에도 방향키로 이동. 원래 발사·애니메이션·상태 복귀1프레임 보존. B대시1.0은 원래 지상 공격 경직 유지.
    
    3/2 지역 이동 | 기본 실행 대기
    마을6+던전18 목적지. 방문한 곳 노랑/미방문 흰색. 선택과 확인 후 이동,진행 아이템/이벤트 플래그는 부여하지 않음.
    
    3/3 던전 탈출 | 기본 실행 대기
    지원되는 45개 방에서 바깥 시작점으로 이동. 확인 후 이동하며 보상 이벤트를 실행하지 않음.
    
    저장·이어하기
    타이틀의 악마의 숫자에서 미리 채워진 저장 암호를 확인. 현재 구역 입구로 재개하며 전원이 꺼져도 설정/방문 기록과 소지품·영혼·목숨을 유지. 순간 위치 저장은 아님.

### 전후 비교

<p>
<a href="versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png"><img src="versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png" width="320" alt="v0.8.5 전후 비교 1" title="(레드아리마 KR v0.8.5_01) Red Arremer - Makaimura Gaiden (Japan) 전후비교.png"></a>
</p>

### 다운로드

| 종류 | 파일 | 크기 |
| --- | --- | --- |
| 패치 | [(레드아리마 KR v0.8.5\_01) Red Arremer - Makaimura Gaiden (Japan).xdelta](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/gbc-42f4e676/versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29.xdelta) | 69.8 KiB |
| HTML 패처 | [(레드아리마 KR v0.8.5\_01) Red Arremer - Makaimura Gaiden (Japan) 패처.html](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/gbc-42f4e676/versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29%20%ED%8C%A8%EC%B2%98.html) | 114.7 KiB |
| 배포문서 | [(레드아리마 KR v0.8.5\_01) Red Arremer - Makaimura Gaiden (Japan) 배포문서.txt](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/gbc-42f4e676/versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29%20%EB%B0%B0%ED%8F%AC%EB%AC%B8%EC%84%9C.txt) | 3.3 KiB |
| 스크린샷 | [(레드아리마 KR v0.8.5\_01) Red Arremer - Makaimura Gaiden (Japan) 스샷\_05.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/gbc-42f4e676/versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29%20%EC%8A%A4%EC%83%B7_05.png) | 3.1 MiB |
| 스크린샷 | [(레드아리마 KR v0.8.5\_01) Red Arremer - Makaimura Gaiden (Japan) 스샷\_04.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/gbc-42f4e676/versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29%20%EC%8A%A4%EC%83%B7_04.png) | 3.2 MiB |
| 스크린샷 | [(레드아리마 KR v0.8.5\_01) Red Arremer - Makaimura Gaiden (Japan) 스샷\_03.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/gbc-42f4e676/versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29%20%EC%8A%A4%EC%83%B7_03.png) | 3.0 MiB |
| 스크린샷 | [(레드아리마 KR v0.8.5\_01) Red Arremer - Makaimura Gaiden (Japan) 스샷\_02.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/gbc-42f4e676/versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29%20%EC%8A%A4%EC%83%B7_02.png) | 2.9 MiB |
| 스크린샷 | [(레드아리마 KR v0.8.5\_01) Red Arremer - Makaimura Gaiden (Japan) 스샷\_01.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/gbc-42f4e676/versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29%20%EC%8A%A4%EC%83%B7_01.png) | 2.8 MiB |

### 스크린샷

#### 스크린샷 1

![스크린샷 1](versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29%20%EC%8A%A4%EC%83%B7_01.png)

#### 스크린샷 2

![스크린샷 2](versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29%20%EC%8A%A4%EC%83%B7_02.png)

#### 스크린샷 3

![스크린샷 3](versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29%20%EC%8A%A4%EC%83%B7_03.png)

#### 스크린샷 4

![스크린샷 4](versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29%20%EC%8A%A4%EC%83%B7_04.png)

#### 스크린샷 5

![스크린샷 5](versions/v0.8.5/files/%28%EB%A0%88%EB%93%9C%EC%95%84%EB%A6%AC%EB%A7%88%20KR%20v0.8.5_01%29%20Red%20Arremer%20-%20Makaimura%20Gaiden%20%28Japan%29%20%EC%8A%A4%EC%83%B7_05.png)


---

이 글은 한글패치 보관소에서 생성했습니다.
