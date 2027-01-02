# 개구리는 누굴 위해 종을 울리나

> **검수 제보 안내**  
> 오류나 어색한 문장을 찾으셨다면 [한글패치 검수자료 작성도구](https://bambabo-cmd.github.io/kr-patches/qa/)로 작성해서 보내 주세요.

**기종:** GBC · **최신:** v1.1

![플레이 화면 미리보기](versions/v1.1/preview/scroll-preview.gif)

[40장 모아보기 · 4×10](versions/v1.1/preview/contact-sheet-4x10.png)

[전체 작품 목록](../../README.md)

## 버전 기록

| 버전 | 배포일 | 파일 수 | 전후 비교 |
| --- | --- | --- | --- |
| v1.1 | 2026-11-12 | 11 | [비교 1](versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png) · [비교 2](versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90-2.png) · [비교 3](versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90-3.png) · [비교 4](versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90-4.png) |

## v1.1

**배포일:** 2026-11-12

### 배포 내용

    [패치별 적용 대상]
    files/(개구리를 위해 종은 울린다 KR v1.1_01) Kaeru no Tame ni Kane wa Naru (Japan).xdelta   →   원본용
    [/적용 대상]
    
    개구리를 위하여 종은 울린다 · 한글 DX 메뉴 수정본
    2026.11.12 · 24판
    
    20판 E6542FB9를 기준으로 메뉴 오류를 수정했습니다.
    
    새 게임 소지품 12칸의 초기 데이터와 지형 렌더링 코드가 같은 ROM 영역을 사용하던 문제를 수정했습니다.
    지형 코드를 옮기고 소지품 초기값을 원본처럼 복원했습니다.
    구판에서 저장한 소지품은 확인된 잘못된 초기값만 복구하며, 실제로 획득한 아이템을 유지합니다.
    
    사용 방법
    1. 수정 ROM으로 실행한 뒤 기존 일기 저장을 불러옵니다.
    2. 이미 메뉴가 열린 상태의 옛 순간저장을 불러왔다면 START로 닫고 다시 엽니다.
    3. 복구 후 게임 내 저장을 하면 정상 소지품 값으로 기록됩니다.
    
    완성 ROM   kaeru_kr_dx_20261107_16_opening_continuous.gbc
    CRC32      67DB61E7
    SHA-256    295145a0208f3a32a75d570dfba41ec5503fb6661cae70bbacd02a3ea642d672
    
    패치 선택
    20판 E6542FB9      kaeru_dx24_menu_from20.xdelta
    일본 원본 C18CD57A  (개구리를 위해 종은 울린다 KR v1.1_01) Kaeru no Tame ni Kane wa Naru (Japan).xdelta
    
    빌드 방법과 변경 소스는 source 폴더에 있습니다.
    실행 검수 환경과 결과는 검증결과.txt와 verification 폴더에 있습니다.

### 전후 비교

<p>
<a href="versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png"><img src="versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png" width="320" alt="v1.1 전후 비교 1" title="(개구리를 위해 종은 울린다 KR v1.1_01) Kaeru no Tame ni Kane wa Naru (Japan) 전후비교.png"></a>
<a href="versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90-2.png"><img src="versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90-2.png" width="320" alt="v1.1 전후 비교 2" title="(개구리를 위해 종은 울린다 KR v1.1_01) Kaeru no Tame ni Kane wa Naru (Japan) 전후비교-2.png"></a>
<a href="versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90-3.png"><img src="versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90-3.png" width="320" alt="v1.1 전후 비교 3" title="(개구리를 위해 종은 울린다 KR v1.1_01) Kaeru no Tame ni Kane wa Naru (Japan) 전후비교-3.png"></a>
<a href="versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90-4.png"><img src="versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90-4.png" width="320" alt="v1.1 전후 비교 4" title="(개구리를 위해 종은 울린다 KR v1.1_01) Kaeru no Tame ni Kane wa Naru (Japan) 전후비교-4.png"></a>
</p>

### 다운로드

| 종류 | 파일 | 크기 |
| --- | --- | --- |
| 패치 | [(개구리를 위해 종은 울린다 KR v1.1\_01) Kaeru no Tame ni Kane wa Naru (Japan).xdelta](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/gbc-2452ae66/versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29.xdelta) | 155.6 KiB |
| 배포문서 | [(개구리를 위해 종은 울린다 KR v1.1\_01) Kaeru no Tame ni Kane wa Naru (Japan) 배포문서.txt](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/gbc-2452ae66/versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EB%B0%B0%ED%8F%AC%EB%AC%B8%EC%84%9C.txt) | 1.3 KiB |
| 스크린샷 | [(개구리를 위해 종은 울린다 KR v1.1\_01) Kaeru no Tame ni Kane wa Naru (Japan) 스샷\_05.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/gbc-2452ae66/versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%8A%A4%EC%83%B7_05.png) | 2.2 MiB |
| 스크린샷 | [(개구리를 위해 종은 울린다 KR v1.1\_01) Kaeru no Tame ni Kane wa Naru (Japan) 스샷\_04.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/gbc-2452ae66/versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%8A%A4%EC%83%B7_04.png) | 2.0 MiB |
| 스크린샷 | [(개구리를 위해 종은 울린다 KR v1.1\_01) Kaeru no Tame ni Kane wa Naru (Japan) 스샷\_03.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/gbc-2452ae66/versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%8A%A4%EC%83%B7_03.png) | 1.9 MiB |
| 스크린샷 | [(개구리를 위해 종은 울린다 KR v1.1\_01) Kaeru no Tame ni Kane wa Naru (Japan) 스샷\_02.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/gbc-2452ae66/versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%8A%A4%EC%83%B7_02.png) | 1.3 MiB |
| 스크린샷 | [(개구리를 위해 종은 울린다 KR v1.1\_01) Kaeru no Tame ni Kane wa Naru (Japan) 스샷\_01.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/gbc-2452ae66/versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%8A%A4%EC%83%B7_01.png) | 1.9 MiB |

### 스크린샷

#### 스크린샷 1

![스크린샷 1](versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%8A%A4%EC%83%B7_01.png)

#### 스크린샷 2

![스크린샷 2](versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%8A%A4%EC%83%B7_02.png)

#### 스크린샷 3

![스크린샷 3](versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%8A%A4%EC%83%B7_03.png)

#### 스크린샷 4

![스크린샷 4](versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%8A%A4%EC%83%B7_04.png)

#### 스크린샷 5

![스크린샷 5](versions/v1.1/files/%28%EA%B0%9C%EA%B5%AC%EB%A6%AC%EB%A5%BC%20%EC%9C%84%ED%95%B4%20%EC%A2%85%EC%9D%80%20%EC%9A%B8%EB%A6%B0%EB%8B%A4%20KR%20v1.1_01%29%20Kaeru%20no%20Tame%20ni%20Kane%20wa%20Naru%20%28Japan%29%20%EC%8A%A4%EC%83%B7_05.png)


---

이 글은 한글패치 보관소에서 생성했습니다.
