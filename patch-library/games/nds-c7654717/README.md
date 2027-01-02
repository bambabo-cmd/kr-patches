# 매지컬 스타사인

> **검수 제보 안내**  
> 오류나 어색한 문장을 찾으셨다면 [한글패치 검수자료 작성도구](https://bambabo-cmd.github.io/kr-patches/qa/)로 작성해서 보내 주세요.

**기종:** NDS · **최신:** v0.8.6

![플레이 화면 미리보기](versions/v0.8.6/preview/scroll-preview.gif)

[40장 모아보기 · 4×10](versions/v0.8.6/preview/contact-sheet-4x10.png)

## 게임 소개

2006년에 나온 닌텐도 DS용 RPG입니다. 마법학교 학생들이 사라진 마들렌 선생님을 찾아 여러 별을 여행합니다. 낮과 밤, 행성의 위치에 따라 마법의 위력이 달라지고, 전투에서는 때를 맞춰 터치하면 마법이 강해집니다.

| 항목 | 내용 |
| --- | --- |
| 장르 | RPG |

[전체 작품 목록](../../README.md)

## 버전 기록

| 버전 | 배포일 | 파일 수 | 전후 비교 |
| --- | --- | --- | --- |
| v0.8.6 | 2026-12-30 | 11 | [비교 1](versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_%EB%B0%94%EB%80%90%ED%99%94%EB%A9%B4.png) · [비교 2](versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_%EB%B0%94%EB%80%90%ED%99%94%EB%A9%B4-2.png) · [비교 3](versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png) |

## v0.8.6

**배포일:** 2026-12-30

### 배포 내용

    [패치별 적용 대상]
    files/매지컬스타사인_KR_v0.8.6_05_NDS_261230.xdelta   →   일반판(파일명 기준)
    files/매지컬스타사인_KR_v0.8.6_05_NDS_261230_패처.html   →   일반판(파일명 기준)
    [/적용 대상]
    
    *출처 또는 저작자의 동의 없이 해당 파일을 공유하거나, 링크 추출 등의 개인적인 공유 행위를 금합니다. 
    *패치 방법 등의 패치 관련 문의는 해당 출처를 통해 문의 바랍니다. 
    
    아래 작업 양식을 확인하고 올바른 게시판을 선택해주세요. 
    
    1. 작업에 AI를 사용하고, 각종 수정 및 검수를 직접 진행하셨나요? → [회원 한글화 소식] 
    2. 작업에 AI를 온전히 사용하셨나요? → [회원 AI 한글화 소식] 
    
    게임명 :  매지컬 스타사인
    제작자 :  동글이아빠
    플랫폼 :  NDS
    장르 :  RPG
    패치버전 :  0.8.6
    
    원본롬 정보(일본어)
    용량   : 67,108,864 바이트 (64.00 MB)
    MD5    : 474F254F8248EB2444E9390CC3C7D167
    CRC32  : 8447AE2F
    
    내용 :
    2006년에 나온 닌텐도 DS용 RPG입니다. 마법학교 학생들이 사라진 마들렌 선생님을 찾아 여러 별을 여행합니다. 낮과 밤, 행성의 위치에 따라 마법의 위력이 달라지고, 전투에서는 때를 맞춰 터치하면 마법이 강해집니다.
    
    달라진 점
    - SELECT+START 모험 도우미(필드에서 위 화면에 별 운행도가 보일 때 열림, L·R로 쪽 넘김)
      전투 배율 : 공격력, 방어력, 경험치, 블러, 드롭률
      상태 관리 : 즉시 회복, 필드 HP·MP 유지, 전투 마법 MP 유지, 블러 최대, 전투 후 회복
      편의 설정 : 이벤트 힌트, 위치 이름, 인카운터, 대사·걷기·전투 연출 속도, 전투 표시, 전투 음악
    - 장비를 고르면 설명에 실제로 오르는 능력치가 함께 나옵니다.
    - 이름을 한글 여섯 글자까지 조합해 넣을 수 있습니다.
    - 오프닝과 이동 영상의 제목과 별 이름도 한글로 바꿨습니다.
    - 공격 30배는 한 번에 처치, 방어 30배는 피해와 상태 이상을 모두 막습니다.
    - 처음부터 켜져 있는 것은 전투 표시(둘다)입니다. 원작 그대로 즐기려면 도우미 셋째 쪽에서 '없음'으로 바꾸세요. 나머지는 원작 값으로 시작합니다.
    - 바꾼 설정은 게임 안에서 저장하면 함께 기록됩니다. 이전 판의 게임 안 저장(.sav)은 이어서 쓸 수 있지만, 에뮬레이터의 상태 저장은 이어서 쓰지 마세요.
    - 마지막 던전 루프라칸 동굴에서 거대 유충을 쓰러뜨린 뒤에는 밖으로 나갈 수 없습니다(원작과 같음). 들어가기 전에 다른 칸에 저장해 두세요.
    
    원작 이용자가 지적한 불편과 대응
    - 전투가 길고 적을 자주 만남 → 전투 연출 속도, 인카운터, L+R
    - 장비 효과를 보기 어려움 → 장비 설명에 능력치 표시
    - 터치 이동이 불편함 → 원작 방향키 이동에 걷기 속도 추가
    
    편의기능 SELECT+START
    즉시 회복 START+Y (전투에서는 행동을 고르는 차례에, 상태 이상도 회복)
    적 만나지 않기 L+R 누르고 이동
    
    
    __________________________________________________________
    
    v0.8.6_261230
    
    __________________________________________________________
    
    아래는 버전 이력
    
    v0.8.6_261230
    - 모험 도우미를 세 쪽으로 늘리고 공격력·방어력·드롭률 배율, 전투 후 회복, 인카운터, 대사·걷기·전투 속도, 위치 이름, 전투 표시, 전투 음악 추가
    - L+R로 적을 만나지 않고 걷기, 장비 설명의 능력치 표시 추가
    - 영상 여덟 편에 남아 있던 일본어 제목과 별 이름을 한글로 변경
    - 마침표가 다음 줄로 밀리던 대사 한 곳, 통신 던전의 지명과 아미고의 속성 이름 수정
    
    v0.8.3_261229
    - START+Y 회복이 전투 중에도 되고 상태 이상 일곱 가지도 풀리도록 수정
    - 위 화면 지도에 남아 있던 일본어 지명 약 45장을 한글로 변경
    - 아미고 상세의 깨진 단추, 모험 안내서의 끊긴 구분선, 전멸 문구 수정

### 전후 비교

<p>
<a href="versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_%EB%B0%94%EB%80%90%ED%99%94%EB%A9%B4.png"><img src="versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_%EB%B0%94%EB%80%90%ED%99%94%EB%A9%B4.png" width="320" alt="v0.8.6 전후 비교 1" title="매지컬스타사인_KR_v0.8.6_05_NDS_261230_스샷_바뀐화면.png"></a>
<a href="versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_%EB%B0%94%EB%80%90%ED%99%94%EB%A9%B4-2.png"><img src="versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_%EB%B0%94%EB%80%90%ED%99%94%EB%A9%B4-2.png" width="320" alt="v0.8.6 전후 비교 2" title="매지컬스타사인_KR_v0.8.6_05_NDS_261230_스샷_바뀐화면-2.png"></a>
<a href="versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png"><img src="versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%A0%84%ED%9B%84%EB%B9%84%EA%B5%90.png" width="320" alt="v0.8.6 전후 비교 3" title="매지컬스타사인_KR_v0.8.6_05_NDS_261230_전후비교.png"></a>
</p>

### 다운로드

| 종류 | 파일 | 크기 |
| --- | --- | --- |
| 패치 | [매지컬스타사인\_KR\_v0.8.6\_05\_NDS\_261230.xdelta](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-c7654717/versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230.xdelta) | 2.3 MiB |
| 배포문서 | [매지컬스타사인\_KR\_v0.8.6\_05\_NDS\_261230\_배포문서.txt](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-c7654717/versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EB%B0%B0%ED%8F%AC%EB%AC%B8%EC%84%9C.txt) | 3.8 KiB |
| 스크린샷 | [매지컬스타사인\_KR\_v0.8.6\_05\_NDS\_261230\_스샷\_01\_000-020.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-c7654717/versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_01_000-020.png) | 644.7 KiB |
| 스크린샷 | [매지컬스타사인\_KR\_v0.8.6\_05\_NDS\_261230\_스샷\_02\_020-040.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-c7654717/versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_02_020-040.png) | 597.8 KiB |
| 스크린샷 | [매지컬스타사인\_KR\_v0.8.6\_05\_NDS\_261230\_스샷\_03\_040-060.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-c7654717/versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_03_040-060.png) | 704.1 KiB |
| 스크린샷 | [매지컬스타사인\_KR\_v0.8.6\_05\_NDS\_261230\_스샷\_04\_060-080.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-c7654717/versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_04_060-080.png) | 684.5 KiB |
| 스크린샷 | [매지컬스타사인\_KR\_v0.8.6\_05\_NDS\_261230\_스샷\_05\_080-100.png](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-c7654717/versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_05_080-100.png) | 862.3 KiB |
| HTML 패처 | [매지컬스타사인\_KR\_v0.8.6\_05\_NDS\_261230\_패처.html](https://github.com/bambabo-cmd/kr-patches/raw/refs/heads/main/patch-library/games/nds-c7654717/versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%ED%8C%A8%EC%B2%98.html) | 5.2 MiB |

### 스크린샷

#### 스크린샷 1

![스크린샷 1](versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_01_000-020.png)

#### 스크린샷 2

![스크린샷 2](versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_02_020-040.png)

#### 스크린샷 3

![스크린샷 3](versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_03_040-060.png)

#### 스크린샷 4

![스크린샷 4](versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_04_060-080.png)

#### 스크린샷 5

![스크린샷 5](versions/v0.8.6/files/%EB%A7%A4%EC%A7%80%EC%BB%AC%EC%8A%A4%ED%83%80%EC%82%AC%EC%9D%B8_KR_v0.8.6_05_NDS_261230_%EC%8A%A4%EC%83%B7_05_080-100.png)


---

이 글은 한글패치 보관소에서 생성했습니다.
