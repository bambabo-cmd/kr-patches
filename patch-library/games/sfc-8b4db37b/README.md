# 에메랄드드래곤

> **검수 제보 안내**  
> 오류나 어색한 문장을 찾으셨다면 [한글패치 검수자료 작성도구](https://bambabo-cmd.github.io/kr-patches/qa/)로 작성해서 보내 주세요.

**기종:** SFC · **최신:** v0.8.2A

![플레이 화면 미리보기](versions/v0.8.2A/preview/scroll-preview.gif)

[40장 모아보기 · 4×10](versions/v0.8.2A/preview/contact-sheet-4x10.png)

## 게임 소개

『エメラルドドラゴン』 (EMERALD DRAGON) は、バショウハウスとグローディアが開発したコンピュータRPG。 まず、パソコン用として1989年にPC-8801mkIISR (PC88) 版とPC-9801VM/UV以降 (PC98) 版が、後年にはX68000 (X68k) 版やMSX2版、そしてFM TOWNS (TOWNS) 版が発売された。

| 항목 | 내용 |
| --- | --- |
| 제작연도 | 1995 |
| 제작사 | 알파 시스템 |
| 장르 | 롤플레잉 게임 (RPG) |
| 게임 정보 출처 | [출처](https://ja.wikipedia.org/wiki/%E3%82%A8%E3%83%A1%E3%83%A9%E3%83%AB%E3%83%89%E3%83%89%E3%83%A9%E3%82%B4%E3%83%B3) |

[전체 작품 목록](../../README.md)

## 버전 기록

| 버전 | 배포일 | 파일 수 | 전후 비교 |
| --- | --- | --- | --- |
| v0.8.2A | 2026-11-29 | 10 | [비교 1](versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png) · [비교 2](versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90-2.png) |

## v0.8.2A

**배포일:** 2026-11-29

### 배포 내용

    [패치별 적용 대상]
    files/(에메랄드 드래곤 KR v0.8.2A_01) Emerald Dragon (Japan).xdelta   →   일반판(파일명 기준)
    files/(에메랄드 드래곤 KR v0.8.2A_01) Emerald Dragon (Japan) 패처.html   →   일반판(파일명 기준)
    [/적용 대상]
    
    에메랄드 드래곤 한글판 v0114 · 2026년 11월 29일
    
    실행
    ZIP 파일을 풉니다. 포함된 .sfc를 에뮬레이터에서 여세요.
    기존 게임 내 세이브를 쓰려면 .srm을 백업하고 새 ROM과 같은 이름으로 복사하세요. 게임을 새로 부팅한 뒤 이어하기로 불러오세요.
    
    직접 패치
    .html을 브라우저에서 열고 일본어 원본 .sfc 또는 .smc 파일을 끌어 놓거나 파일 선택 버튼으로 엽니다. 패치 적용하기를 눌러 결과를 저장하세요. HTML 적용기는 512바이트 복사기 헤더를 자동으로 제거합니다.
    xdelta3 사용 시 헤더 없는 원본으로 다음 명령을 실행하세요.
    xdelta3 -d -s "Emerald Dragon (Japan).sfc" "SFC_에메랄드드래곤_19_261129_v0114.xdelta" "에메랄드드래곤_v0114.sfc"
    
    수정 및 확인 내용
    · 전투 명령창의 두 줄과 연출 켬·끔을 한 번에 표시하고 이동 범위가 사라질 때 바닥이 잠시 회색으로 보이던 현상을 수정했습니다.
    · 검증내용.txt와 스크린샷 폴더에서 재현 조건과 버전별 프레임 비교를 확인할 수 있습니다.
    
    지원 원본
    크기 2,097,152바이트
    CRC32 9D0F5F98
    MD5 79fd387b6210c4f4796e01c412083596
    SHA-256 a6eec3329d956e1ddc4acfe3c738387622c10fc95fb9ab63dd5f45be8bec0b16
    
    결과 ROM
    크기 3,145,728바이트
    CRC32 3E676905
    SHA-256 0e6dca44478e801d73515b3e860fa9b2db09ba8d636998a645eb7d79097e0f44

### 전후 비교

<p>
<a href="versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png"><img src="versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png" width="320" alt="v0.8.2A 전후 비교 1" title="(에메랄드 드래곤 KR v0.8.2A_01) Emerald Dragon (Japan) 전후비교.png"></a>
<a href="versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90-2.png"><img src="versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90-2.png" width="320" alt="v0.8.2A 전후 비교 2" title="(에메랄드 드래곤 KR v0.8.2A_01) Emerald Dragon (Japan) 전후비교-2.png"></a>
</p>

### 다운로드

| 종류 | 파일 | 크기 |
| --- | --- | --- |
| 패치 | [(에메랄드 드래곤 KR v0.8.2A\_01) Emerald Dragon (Japan).xdelta](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-8b4db37b/versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29.xdelta) | 211.6 KiB |
| HTML 패처 | [(에메랄드 드래곤 KR v0.8.2A\_01) Emerald Dragon (Japan) 패처.html](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-8b4db37b/versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%ED%8C%A8%EC%B2%98.html) | 299.1 KiB |
| 배포문서 | [(에메랄드 드래곤 KR v0.8.2A\_01) Emerald Dragon (Japan) 배포문서.txt](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-8b4db37b/versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EB%B0%B0%ED%8F%AC%EB%AC%B8%EC%84%9C.txt) | 1.4 KiB |
| 스크린샷 | [(에메랄드 드래곤 KR v0.8.2A\_01) Emerald Dragon (Japan) 스샷\_05.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-8b4db37b/versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%8A%A4%EC%83%B7_05.png) | 1.2 MiB |
| 스크린샷 | [(에메랄드 드래곤 KR v0.8.2A\_01) Emerald Dragon (Japan) 스샷\_04.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-8b4db37b/versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%8A%A4%EC%83%B7_04.png) | 1.5 MiB |
| 스크린샷 | [(에메랄드 드래곤 KR v0.8.2A\_01) Emerald Dragon (Japan) 스샷\_03.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-8b4db37b/versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%8A%A4%EC%83%B7_03.png) | 1.2 MiB |
| 스크린샷 | [(에메랄드 드래곤 KR v0.8.2A\_01) Emerald Dragon (Japan) 스샷\_02.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-8b4db37b/versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%8A%A4%EC%83%B7_02.png) | 5.9 MiB |
| 스크린샷 | [(에메랄드 드래곤 KR v0.8.2A\_01) Emerald Dragon (Japan) 스샷\_01.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/sfc-8b4db37b/versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%8A%A4%EC%83%B7_01.png) | 5.7 MiB |

### 스크린샷

#### 스크린샷 1

![스크린샷 1](versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%8A%A4%EC%83%B7_01.png)

#### 스크린샷 2

![스크린샷 2](versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%8A%A4%EC%83%B7_02.png)

#### 스크린샷 3

![스크린샷 3](versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%8A%A4%EC%83%B7_03.png)

#### 스크린샷 4

![스크린샷 4](versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%8A%A4%EC%83%B7_04.png)

#### 스크린샷 5

![스크린샷 5](versions/v0.8.2A/files/%28%EC%97%90%EB%A9%94%EB%9E%84%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4%20KR%20v0.8.2A_01%29%20Emerald%20Dragon%20%28Japan%29%20%EC%8A%A4%EC%83%B7_05.png)


---

이 글은 한글패치 보관소에서 생성했습니다.
