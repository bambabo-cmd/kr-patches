# 스타오션

> **검수 제보 안내**  
> 오류나 어색한 문장을 찾으셨다면 [한글패치 검수자료 작성도구](https://bambabo-cmd.github.io/kr-patches/qa/)로 작성해서 보내 주세요.

**기종:** SFC · **최신:** v1.0D

![플레이 화면 미리보기](versions/v1.0D/preview/scroll-preview.gif)

[40장 모아보기 · 4×10](versions/v1.0D/preview/contact-sheet-4x10.png)

## 게임 소개

스타 오션(Star Ocean)은 1996년에 트라이에이스가 개발하고 에닉스가 슈퍼 패미컴용으로 배급한 액션 롤플레잉 게임이다. 또한, 당시 시스템으로서는 드물게 게임 인트로와 전투 중 대사 출력 시 성우의 음성을 삽입했다.

| 항목 | 내용 |
| --- | --- |
| 제작연도 | 1996 |
| 제작사 | 트라이에이스 |
| 장르 | 액션 RPG, 스페이스 오페라 게임 |
| 게임 정보 출처 | [출처](https://ko.wikipedia.org/wiki/%EC%8A%A4%ED%83%80_%EC%98%A4%EC%85%98_%28%EB%B9%84%EB%94%94%EC%98%A4_%EA%B2%8C%EC%9E%84%29) |

[전체 작품 목록](../../README.md)

## 버전 기록

| 버전 | 배포일 | 파일 수 | 전후 비교 |
| --- | --- | --- | --- |
| v1.0D | 2026-11-06 | 7 | — |

## v1.0D

**배포일:** 2026-11-06

### 배포 내용

    [패치별 적용 대상]
    files/(스타오션 KR v1.0D_01) Star Ocean (Japan).xdelta   →   일반판(파일명 기준)
    [/적용 대상]
    
    스타오션 04r14 · 우주선 자막 재빌드
    
    Python 3 표준 라이브러리만 필요합니다. 이 폴더의 subtitles.json에서 15개 줄의 내용을 편집한 뒤 다음 명령을 실행합니다. 입력은 헤더 없는 04r13 한국어 롬입니다. 파일 이름에 공백이 있으면 큰따옴표로 감싸세요.
    
      python build.py 04r13.sfc 04r14.sfc --report streams.json
    
    숫자_1은 윗줄, 숫자_2는 아랫줄입니다. 12개 화면의 15개 줄을 원본 위치에 다시 압축합니다. 208픽셀이나 일본판 압축 슬롯 용량을 넘는 줄은 키와 함께 오류를 표시합니다. 이 경우 해당 줄을 짧게 수정하세요. 글꼴은 입력 롬에 들어 있는 ThinMulmaru 비트맵에서 읽습니다. 완성형 한글 11,172자, 호환 자모 51자, 표시 가능한 ASCII를 지원합니다. 기존 15줄의 타일을 재현해 입력을 확인하고 새 데이터의 압축을 다시 풀어 원본 렌더링과 비교합니다.
    
    기본 문안으로 만든 배포본의 CRC32는 2F6DB3E0, SHA-256은 74b02148df2e50f57a7b7d90af5f316ccfcd7556fec36eaea7c4a07eeeefedf7입니다. verified_streams.json에는 각 줄의 폭·실제 압축 크기·공간 용량·타일 SHA-256이 있습니다.
    
    별도로 제공되는 .xdelta 패치는 헤더 없는 일본판(SHA-256 efae37be832d0ea1490784d57bef00761a8bf0b5bcef9c23f558e063441c3876, CRC32 3DBDFDBF)을 입력으로 사용합니다.
    
      xdelta3 -d -s original.sfc release.xdelta 04r14.sfc

### 다운로드

| 종류 | 파일 | 크기 |
| --- | --- | --- |
| 배포문서 | [(스타오션 KR v1.0D\_01) Star Ocean (Japan) 배포문서.txt](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-a089f98a/versions/v1.0D/files/%28%EC%8A%A4%ED%83%80%EC%98%A4%EC%85%98%20KR%20v1.0D_01%29%20Star%20Ocean%20%28Japan%29%20%EB%B0%B0%ED%8F%AC%EB%AC%B8%EC%84%9C.txt) | 1.4 KiB |
| 패치 | [(스타오션 KR v1.0D\_01) Star Ocean (Japan).xdelta](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-a089f98a/versions/v1.0D/files/%28%EC%8A%A4%ED%83%80%EC%98%A4%EC%85%98%20KR%20v1.0D_01%29%20Star%20Ocean%20%28Japan%29.xdelta) | 353.6 KiB |
| 스크린샷 | [(스타오션 KR v1.0D\_01) Star Ocean (Japan) 스샷\_05.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-a089f98a/versions/v1.0D/files/%28%EC%8A%A4%ED%83%80%EC%98%A4%EC%85%98%20KR%20v1.0D_01%29%20Star%20Ocean%20%28Japan%29%20%EC%8A%A4%EC%83%B7_05.png) | 1.3 MiB |
| 스크린샷 | [(스타오션 KR v1.0D\_01) Star Ocean (Japan) 스샷\_04.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-a089f98a/versions/v1.0D/files/%28%EC%8A%A4%ED%83%80%EC%98%A4%EC%85%98%20KR%20v1.0D_01%29%20Star%20Ocean%20%28Japan%29%20%EC%8A%A4%EC%83%B7_04.png) | 5.9 MiB |
| 스크린샷 | [(스타오션 KR v1.0D\_01) Star Ocean (Japan) 스샷\_03.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-a089f98a/versions/v1.0D/files/%28%EC%8A%A4%ED%83%80%EC%98%A4%EC%85%98%20KR%20v1.0D_01%29%20Star%20Ocean%20%28Japan%29%20%EC%8A%A4%EC%83%B7_03.png) | 2.5 MiB |
| 스크린샷 | [(스타오션 KR v1.0D\_01) Star Ocean (Japan) 스샷\_02.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-a089f98a/versions/v1.0D/files/%28%EC%8A%A4%ED%83%80%EC%98%A4%EC%85%98%20KR%20v1.0D_01%29%20Star%20Ocean%20%28Japan%29%20%EC%8A%A4%EC%83%B7_02.png) | 2.1 MiB |
| 스크린샷 | [(스타오션 KR v1.0D\_01) Star Ocean (Japan) 스샷\_01.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-a089f98a/versions/v1.0D/files/%28%EC%8A%A4%ED%83%80%EC%98%A4%EC%85%98%20KR%20v1.0D_01%29%20Star%20Ocean%20%28Japan%29%20%EC%8A%A4%EC%83%B7_01.png) | 4.1 MiB |

### 스크린샷

#### 스크린샷 1

![스크린샷 1](versions/v1.0D/files/%28%EC%8A%A4%ED%83%80%EC%98%A4%EC%85%98%20KR%20v1.0D_01%29%20Star%20Ocean%20%28Japan%29%20%EC%8A%A4%EC%83%B7_01.png)

#### 스크린샷 2

![스크린샷 2](versions/v1.0D/files/%28%EC%8A%A4%ED%83%80%EC%98%A4%EC%85%98%20KR%20v1.0D_01%29%20Star%20Ocean%20%28Japan%29%20%EC%8A%A4%EC%83%B7_02.png)

#### 스크린샷 3

![스크린샷 3](versions/v1.0D/files/%28%EC%8A%A4%ED%83%80%EC%98%A4%EC%85%98%20KR%20v1.0D_01%29%20Star%20Ocean%20%28Japan%29%20%EC%8A%A4%EC%83%B7_03.png)

#### 스크린샷 4

![스크린샷 4](versions/v1.0D/files/%28%EC%8A%A4%ED%83%80%EC%98%A4%EC%85%98%20KR%20v1.0D_01%29%20Star%20Ocean%20%28Japan%29%20%EC%8A%A4%EC%83%B7_04.png)

#### 스크린샷 5

![스크린샷 5](versions/v1.0D/files/%28%EC%8A%A4%ED%83%80%EC%98%A4%EC%85%98%20KR%20v1.0D_01%29%20Star%20Ocean%20%28Japan%29%20%EC%8A%A4%EC%83%B7_05.png)


---

이 글은 한글패치 보관소에서 생성했습니다.
