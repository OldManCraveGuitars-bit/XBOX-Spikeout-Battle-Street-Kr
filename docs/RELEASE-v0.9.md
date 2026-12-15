![스파이크아웃 배틀 스트리트 한글 타이틀](https://raw.githubusercontent.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/v0.9/docs/screenshots/v0.9/title.png)

# 스파이크아웃 배틀 스트리트 한국어 패치 v0.9

**[Windows 한글 패처 EXE · 코드 13 포함](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/download/v0.9/Spikeout-Battle-Street-Kr-Patcher-v0.9-QA2-code13.exe) · [Android 통합 QA2 코드 13 APK](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/download/v0.9/hakuX-Integrated-QA2-code13.apk) · [전체 다운로드](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/tag/v0.9)**

일본판 원본 ISO·XISO와 기존 **v0.8 한글 XISO**를 지원합니다. v0.9 게임 파일을 이미 쓰고 있다면 통합 QA2 앱만 업데이트하세요.

> **정상 플레이를 확인한 환경은 첨부한 Android용 hakuX 개조판입니다.** PC 에뮬레이터에서는 정상 플레이를 확인하지 못했습니다. 일부 배경 조명에 미세한 깨짐이 보일 수 있으며 기기에 따라 별도 그래픽 드라이버가 필요할 수 있습니다.

## Android 통합 QA2 코드 13 · 2026-12-16

중간 저장 후 캐시를 정리하는 시간을 줄였습니다. 스파이크아웃에서는 로그아웃해도 열려 있는 Xbox Live 캐시 파일 때문에 중간 저장이 막히던 문제도 고쳤습니다. 실제 게임 세이브를 기록 중일 때는 계속 중간 저장을 차단합니다.

게임 중 **뒤로 가기 → Save state → 빈 슬롯**으로 저장하고 **Load state**에서 같은 슬롯을 불러오세요. 첫 저장은 캐시 복사에 몇 초 걸릴 수 있습니다. 저장이 끝날 때까지 앱을 종료하지 마세요.

노바에서 Xbox Live 로그인 상태와 로그아웃 상태, 트레이닝 대전 중에 각각 저장과 불러오기를 확인했습니다. 온라인 대전 연결까지 복원되는지는 확인하지 않았습니다.

기존 QA2를 삭제하지 말고 업데이트하세요. 새 패처에는 같은 APK가 들어 있습니다. 릴리스에서 `code13`이 붙은 파일을 선택하세요. [코드 13 배포 파일 SHA-256](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/download/v0.9/Spikeout-v0.9-code13-SHA256SUMS.txt) · [대응 소스](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/download/v0.9/hakuX-Integrated-QA2-code13-source.zip)

## v0.9 변경점

- 타이틀 로고와 시작 안내를 한글로 바꿨습니다. ‘플레이어 선택’과 ‘메인 메뉴’ 등 상단 제목의 획을 가늘게 조정하고, 밝은 배경에서도 잘 읽히도록 제목과 하단 조작 안내에 검은 테두리를 둘렀습니다.
- 캐릭터 선택 화면과 이름 표기 62곳에 한글 이름 61종을 적용했습니다. 플레이어가 정한 이름과 전투 중 체력 막대의 영문 이름은 유지합니다.
- **동영상 대사가 왼쪽에서만 들리던 현상**과 트레이닝에서 캐릭터를 바꾸다가 게임이 종료되는 문제를 통합 QA2에서 수정했습니다. 이 두 수정은 APK를 설치해야 적용됩니다.
- 일본어 메시지 1,108개와 실행 파일 문구 29개의 번역, 영상 15개의 자막 277구간, 대사 테두리와 반각 공백을 유지합니다. 원본 영상과 음성은 그대로입니다.

| 플레이어 선택 | 메인 메뉴 |
| --- | --- |
| ![플레이어 선택](https://raw.githubusercontent.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/v0.9/docs/screenshots/v0.9/player-select.png) | ![메인 메뉴](https://raw.githubusercontent.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/v0.9/docs/screenshots/v0.9/main-menu.png) |
| **캐릭터 선택** | **오프닝 자막** |
| ![트레이닝의 한글 캐릭터 이름](https://raw.githubusercontent.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/v0.9/docs/screenshots/v0.9/training.png) | ![오프닝 자막](https://raw.githubusercontent.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/v0.9/docs/screenshots/v0.9/opening.png) |

## 설치 순서

1. Windows에서 `Spikeout-Battle-Street-Kr-Patcher-v0.9-QA2-code13.exe`를 실행합니다. 패치할 원본 또는 v0.8 파일과 새 저장 위치를 선택하고 **한국어 패치 시작**을 누릅니다. 약 1.3GB의 여유 공간이 필요합니다.
2. Android 기기에 `hakuX-Integrated-QA2-code13.apk`를 설치합니다. EXE의 **통합 QA2 코드 13 APK 저장** 버튼으로 추출해도 같은 파일입니다.
3. `Spikeout-Battle-Street-KO-0.9.xiso.iso`를 게임 폴더에 넣고 **hakuX Integrated QA2**에서 게임 목록을 갱신합니다. 동일한 게임의 다른 버전이 있으면 목록에 하나만 보일 수 있습니다. 한글 타이틀 로고로 확인하세요.
4. 기존 게임 내 저장을 불러오려면 게임을 새로 부팅한 뒤 플레이어를 선택합니다. 일본어 슬롯을 자동 선택하며, 검증에 사용한 콘솔 언어는 `日本語`입니다.

**기존 렌타 히어로 QA2 사용자는 앱을 삭제하지 말고 업데이트하세요.** 공식 앱, 령 II용 QA1, 과거 스파이크아웃 전용판과는 저장 공간이 다릅니다. 해당 앱을 사용했다면 Xbox 하드 디스크 메뉴에서 일반 세이브 ZIP을 내보낸 뒤 QA2에서 가져오세요. 같은 슬롯은 교체되므로 먼저 백업하세요.

## 에뮬레이터와 호환성

이번 통합 QA2는 **hakuX 1.3.0 기반 비공식 개조판**입니다. 공식 1.3.0은 실행 파일의 구역을 256개까지 읽습니다. 원본은 398개, 한글판은 399개라 화면을 그리기 전에 실행 파일을 불러오지 못합니다. Mesa 드라이버만 바꿔도 이 제한은 그대로입니다. 통합 QA2는 512개까지 읽습니다.

ARM64 Android 9 이상과 Vulkan 지원 GPU가 필요합니다. Android 13, Adreno 740, Turnip Gen8 V38 환경에서 확인했습니다. v0.8 전용 앱과 달리 QA2는 기존 드라이버 설정을 유지하며 Turnip을 자동 설치하지 않습니다. 다른 플랫폼에서는 호환성이 개선된 후속 에뮬레이터나 Xbox 실기를 고려하세요. 실기 실행과 전체 스토리 완주는 검증하지 않았습니다.

구형 Xbox Live는 [Insignia](https://insignia.live/games/SE-041)에 등록한 콘솔과 계정이 필요합니다. 게임 내 로그인과 메뉴 진입을 확인했으며 온라인 대전은 검증하지 않았습니다. 앱에 계정이나 개인 세이브가 포함되지 않습니다.

## 검증과 해시

세 종류의 입력에서 각각 6,316개 파일을 확인하고 17개를 패치해 같은 결과를 얻었습니다. 원본은 보존하며 이미 생성된 파일에는 덮어쓰지 않습니다. 본인이 보유한 일본판 게임에 적용하는 차분 패치로, 게임 이미지는 제공하지 않습니다.

| 게임 이미지 | SHA-256 |
| --- | --- |
| 일본판 원본 ISO | `8e1784cb2baebf659e191c92e57574c1c13395ab77faed6b1133cf77f0288ecb` |
| 일본판 검증용 XISO | `08fb21d276b81315a656c33dc27e9fa30315a4b1a8c6dbece247a0b5d96988a4` |
| v0.8 한글 XISO | `81d13c30379430e11d819f27441b63b2c9702247e2c3bd7096a69ab78a3cb7da` |
| **v0.9 한글 XISO** | `a9fb4d71af08742ae872f469b7af9e0168cd42c4c284d84e61f7e338a52b8d9d` |

[배포 파일 SHA-256](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/blob/main/docs/HASHES.md) · [에뮬레이터와 음성 측정](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/blob/main/docs/EMULATOR.md) · [QA2 대응 소스 및 라이선스](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/download/v0.9/hakuX-Integrated-QA2-code13-source.zip) · [패처 검증](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/blob/main/docs/patcher-verification.json)
