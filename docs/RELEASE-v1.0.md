![스파이크아웃 배틀 스트리트 한글 타이틀](https://raw.githubusercontent.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/v1.0/docs/screenshots/v0.9/title.png)

# 스파이크아웃 배틀 스트리트 비공식 한글패치 정식 버전 v1.0

**Localized into Korean by GiKakNo**

**[Windows 패처 EXE](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/download/v1.0/Spikeout-Battle-Street-Kr-Patcher-v1.0.exe) · [Android QA2 코드 13 APK](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/download/v1.0/hakuX-Integrated-QA2-code13.apk) · [배포 파일 전체](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/tag/v1.0)**

[SHA-256과 원본 정보](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/blob/v1.0/docs/HASHES.md) · [설치 안내 TXT](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/download/v1.0/README-v1.0-KO.txt) · [에뮬레이터 대응 소스](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/download/v1.0/hakuX-Integrated-QA2-code13-source.zip)

일본판 원본 ISO·XISO와 한글판 v0.8·v0.9 XISO를 지원합니다. **기존 한글판도 새 패처로 게임 파일을 한 번 업데이트하세요.** 통합 QA2 코드 13은 그대로 사용하면 됩니다.

> **플레이를 확인한 에뮬레이터는 첨부한 Android용 hakuX 개조판입니다.** PC 에뮬레이터에서는 정상 플레이를 확인하지 못했습니다. 일부 배경 광원이 미세하게 깨질 수 있으며 기기에 따라 별도 그래픽 드라이버가 필요합니다.

## v1.0에서 달라진 점

- 일본어 대사 448개, 시스템 메시지 660개, 실행 파일 문구 29개를 원문과 대조했습니다. 대사 126곳, 메뉴와 안내 65곳, 실행 파일 문구 5곳을 다듬었습니다. 중복 장면은 표시 위치별로 셌습니다.
- 일행과 엇갈린 상황, 농구장에 숨는 장면, 아군 피해 설정과 친구 전용 자리 수 등 문맥에 따라 뜻이 달라지는 표현을 수정했습니다. 오프닝과 본편에서 반복되는 대사도 맞췄습니다.
- 엔딩의 **Special Thanks** 다음에 **Localized into Korean by**와 **GiKakNo**가 두 줄로 올라온 뒤 원본 **Presented by SEGA** 로고가 나옵니다. 원작 제작진 26개 항목과 이름 152개를 보존했습니다.
- 한글 타이틀과 시작 안내, 검은 테두리가 있는 메뉴 제목과 자막, 캐릭터 이름 61종의 한글 표기를 유지합니다. 원래 영어로 표시되는 전투 체력 막대 이름과 플레이어가 정한 이름은 그대로입니다.

## 설치와 이어 하기

1. Windows에서 `Spikeout-Battle-Street-Kr-Patcher-v1.0.exe`를 실행합니다. 본인이 보유한 일본판이나 기존 한글 XISO와 새 저장 위치를 선택한 뒤 **한국어 패치 시작**을 누릅니다. 약 1.3GB의 여유 공간이 필요합니다.
2. Android에 `hakuX-Integrated-QA2-code13.apk`를 설치합니다. EXE의 **통합 QA2 코드 13 APK 저장**으로도 같은 파일을 꺼낼 수 있습니다. 이전 통합 QA2는 삭제하지 말고 업데이트하세요.
3. `Spikeout-Battle-Street-KO-1.0.xiso.iso`를 게임 폴더에 넣고 이전 판본을 스캔 폴더 밖에 보관합니다. 앱에서 게임 목록을 새로 고칩니다.
4. 게임을 완전히 종료하고 새 이미지로 부팅한 뒤 플레이어를 선택해 **게임 내 일반 세이브**를 불러오세요. 이전 버전의 중간 저장을 불러오면 예전 문구가 남을 수 있습니다. 한글 데이터는 일본어 슬롯에 들어 있으며 게임이 자동으로 선택합니다.

공식 앱, 령 II용 QA1, 구형 스파이크아웃 전용판은 저장 공간이 다릅니다. Xbox 하드 디스크 메뉴에서 일반 세이브를 ZIP으로 내보낸 뒤 QA2에서 가져오세요. 같은 슬롯은 내용이 교체되므로 먼저 백업하세요.

## 에뮬레이터와 호환성

**hakuX Integrated QA2 코드 13**은 hakuX 1.3.0 기반 비공식 개조판입니다. 공식 1.3.0의 실행 파일 구역 한도는 256개입니다. 일본판은 398개, 한글판은 399개라 공식판은 화면을 그리기 전에 로드가 중단됩니다. Mesa 드라이버만 바꿔도 이 한도는 그대로입니다. 통합 QA2는 최대 512개를 읽습니다.

- ARM64 Android 9 이상과 Vulkan 지원 GPU가 필요합니다. 기존 드라이버 설정을 유지하며 Turnip을 자동 설치하지 않습니다. 다른 환경에서는 호환성이 개선된 후속 에뮬레이터를 기다리거나 Xbox 실기를 고려하세요. 실기 실행은 확인하지 않았습니다.
- 동영상 대사를 양쪽으로 출력하고 트레이닝에서 캐릭터 교체 중 종료되던 문제를 수정한 앱입니다. 스파이크아웃에서 Xbox Live 캐시 때문에 중간 저장이 막히던 문제도 해결했습니다.
- 게임 중 **뒤로 가기 → Save state → 빈 슬롯**으로 저장하고 **Load state**에서 불러옵니다. 첫 저장은 몇 초 걸릴 수 있습니다. 구형 Xbox Live 접속에는 [Insignia](https://insignia.live/games/SE-041)에 등록한 콘솔과 계정이 필요합니다. 온라인 대전과 연결 복귀는 미검증입니다.

## 화면과 검증 범위

아래 화면과 상단 타이틀은 노바에서 확인한 v0.9 기준입니다. v1.0에서는 일부 대사와 안내 문구가 달라졌습니다.

| 플레이어 선택 | 메인 메뉴 |
| --- | --- |
| ![플레이어 선택](https://raw.githubusercontent.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/v1.0/docs/screenshots/v0.9/player-select.png) | ![메인 메뉴](https://raw.githubusercontent.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/v1.0/docs/screenshots/v0.9/main-menu.png) |
| **캐릭터 선택** | **오프닝 자막** |
| ![캐릭터 선택](https://raw.githubusercontent.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/v1.0/docs/screenshots/v0.9/training.png) | ![오프닝 자막](https://raw.githubusercontent.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/v1.0/docs/screenshots/v0.9/opening.png) |

v1.0 패처로 네 종류의 입력에서 각각 파일 6,316개를 대조하고 18개에 패치를 적용해 동일한 XISO를 생성했습니다. 영상 15개의 원본과 재생 타이밍은 유지했으며 자막 277구간을 확인했습니다. PC에서 게임의 글꼴 및 크레딧 표시 코드를 실행해 문구와 배치를 검사했습니다. **v1.0으로 노바에서 엔딩까지 직접 플레이하는 검증은 하지 않았습니다.**

| 게임 이미지 | SHA-256 |
| --- | --- |
| 일본판 원본 ISO | `8e1784cb2baebf659e191c92e57574c1c13395ab77faed6b1133cf77f0288ecb` |
| 일본판 검증용 XISO | `08fb21d276b81315a656c33dc27e9fa30315a4b1a8c6dbece247a0b5d96988a4` |
| v0.8 한글 XISO | `81d13c30379430e11d819f27441b63b2c9702247e2c3bd7096a69ab78a3cb7da` |
| v0.9 한글 XISO | `a9fb4d71af08742ae872f469b7af9e0168cd42c4c284d84e61f7e338a52b8d9d` |
| **v1.0 한글 XISO** | `076a590deb1edeb0d1249aa30bfa8e1e671d881c9554bfa17c1bc74616ab2479` |

[검수 기록](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/blob/v1.0/docs/verification-v1.0.json) · [크레딧 검사](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/blob/v1.0/docs/credits-qa.json) · [패처 검증](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/blob/v1.0/docs/patcher-verification.json) · [에뮬레이터와 음성 측정](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/blob/v1.0/docs/EMULATOR.md)

게임 이미지, BIOS, 계정과 세이브는 배포하지 않습니다. 한글패치 정식 버전 v1.0은 비공식 팬 번역입니다.
