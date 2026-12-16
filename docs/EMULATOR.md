# hakuX Integrated QA2 · 코드 13

**[Android APK 다운로드](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/download/v1.0/hakuX-Integrated-QA2-code13.apk)** · [대응 소스와 라이선스](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/download/v1.0/hakuX-Integrated-QA2-code13-source.zip) · [SHA-256](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/download/v1.0/hakuX-Integrated-QA2-code13-SHA256SUMS.txt)

중간 저장 후 캐시를 정리하는 시간을 줄였습니다. 스파이크아웃에서는 로그아웃해도 열려 있는 Xbox Live 캐시 파일 때문에 중간 저장이 막히던 문제도 고쳤습니다. 실제 게임 세이브를 기록 중일 때는 계속 중간 저장을 차단합니다.

게임 중 **뒤로 가기 → Save state → 빈 슬롯**으로 저장하고 **Load state**에서 같은 슬롯을 불러오세요. 첫 저장은 캐시 복사에 몇 초 걸릴 수 있습니다. 저장이 끝날 때까지 앱을 종료하지 마세요.

**hakuX Integrated QA2**를 한 번 설치하면 령 II, 환마 귀무자, 렌타 히어로 No.1, 스파이크아웃을 실행할 수 있습니다.

- **기존 통합 QA2를 쓰고 있다면** 앱을 삭제하지 말고 업데이트하세요. 같은 패키지와 서명을 사용해 기존 설정과 세이브를 유지합니다.
- **QA1, FFII QA, Spikeout KR 또는 공식 앱을 쓴다면** QA2가 별도 설치됩니다. 원래 앱의 Xbox 하드 디스크 메뉴에서 일반 세이브를 ZIP으로 내보내고 QA2로 가져오세요. 같은 슬롯은 교체되므로 먼저 백업하고, 새 앱에서 불러오기를 확인할 때까지 기존 앱을 보관하세요.
- hakuX 1.3.0 기반 비공식 테스트판입니다. ARM64 Android 9 이상과 Vulkan 지원 GPU가 필요합니다. 기존 드라이버 설정을 유지하며 Turnip을 자동 설치하지 않습니다. 기기에 따라 별도 호환 드라이버가 필요할 수 있습니다.

령 II 촬영 화면 백화, 귀무자 배경 가림, 렌타 히어로 부팅 문제와 스파이크아웃 실행 파일 로드 제한 수정을 유지했습니다. 스파이크아웃 동영상의 대사를 양쪽에서 들을 수 있고 트레이닝 중 캐릭터도 바꿀 수 있습니다.

패키지는 `com.rfandango.haku_x.integratedqa`, 버전은 `1.3.0-integrated-qa2-savefix`입니다. 초기 동작을 확인한 환경은 Android 13, Adreno 740, Turnip Gen8 V38입니다. QA2는 디버깅이 가능한 테스트 빌드입니다. 신뢰하는 기기에서 사용하고 개인정보가 들어 있는 전체 백업은 공개하지 마세요.

## 노바 중간 저장 검증 · 게임 v0.9

v1.0에도 같은 코드 13 APK를 제공합니다. 아래 측정은 한글판 v0.9를 사용했습니다.

노바에서 Xbox Live 로그인 상태와 로그아웃 상태, 트레이닝 대전 중에 각각 저장과 불러오기를 확인했습니다. 온라인 대전 연결까지 복원되는지는 확인하지 않았습니다. 테스트에서는 캐시를 처음 복사하는 데 4.74초가 걸렸습니다. 이후 측정값은 아래와 같습니다. 기기와 캐시 크기에 따라 시간은 달라집니다.

| 확인한 상황 | 저장 | 불러오기 |
| --- | ---: | ---: |
| Xbox Live 로그인 후 메뉴 | 288ms | 266ms |
| 로그아웃 후 트레이닝 선택 | 303ms | 265ms |
| 트레이닝 대전 중 | 365ms | 306ms |

스파이크아웃(`0x53450029`)이 `E:\CACHE\LocalCache00.bin`과 `LocalCache02.bin`에 기록한 뒤 파일을 계속 열어 두면 에뮬레이터가 저장 중으로 판단했습니다. 코드 13은 일시 정지 상태에서 해당 게임의 `LocalCache` 뒤에 숫자 두 자리가 붙는 동일 경로의 `.bin` 파일만 검사해 디스크와 동기화합니다. 동기화에 실패하거나 실제 세이브를 쓰고 있다면 중간 저장을 중단합니다. 일반 세이브와 중간 저장의 파일 형식은 바뀌지 않았습니다.

[코드 13 변경 내역](../emulator/qa2-code13.patch)

## 동영상 음성

원본과 한글판의 영상 15개를 대조한 결과 모두 동일했습니다. 스파이크아웃의 동영상 재생 때 중앙 대사와 저역 효과를 좌우로 나누도록 에뮬레이터를 수정했습니다. 일반 스테레오 효과의 좌우 배치는 유지합니다.

오프닝 37~45초 구간의 48 kHz PCM에서 중앙 채널이 왼쪽과 오른쪽에 섞인 비율을 추정했습니다. 수치는 이어폰에서 측정한 음압과는 다릅니다.

| 측정 조건 | 왼쪽 | 오른쪽 |
| --- | ---: | ---: |
| 일본판과 기존 코어 | 0.80974 | 0.00018 |
| v0.8과 기존 코어 | 0.80961 | 0.00014 |
| v0.9와 수정 코어 | 0.57257 | 0.57274 |

[측정 기록](audio-report.json) · [APK 검사](apk-verification.json) · [빌드 안내](../emulator/BUILD.md) · [이전 v0.8 전용판 안내](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/blob/v0.8/docs/EMULATOR.md)

QA2는 위 측정에 쓴 음성 수정을 통합했습니다. 배포 APK에는 측정용 녹음 코드를 넣지 않았습니다. 변경 소스는 [hakuX v1.3.0](https://github.com/rfandango/hakuX/tree/v1.3.0) 기반으로 GPL-3.0-or-later와 각 의존성 라이선스를 따릅니다.
