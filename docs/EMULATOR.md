# hakuX Integrated QA2 · 코드 12

**[Android 통합 QA2 APK 다운로드](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/download/v0.9/hakuX-Integrated-QA2-Spikeout-v0.9.apk)** · [대응 소스와 라이선스](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/download/v0.9/hakuX-Integrated-QA2-Spikeout-source-v0.9.zip) · [SHA-256](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr/releases/download/v0.9/hakuX-Integrated-QA2-Spikeout-SHA256SUMS.txt)

**hakuX Integrated QA2**를 한 번 설치하면 령 II, 환마 귀무자, 렌타 히어로 No.1, 스파이크아웃을 실행할 수 있습니다. 네 릴리스에 같은 파일을 첨부했습니다. 파일명의 Spikeout은 이번에 추가한 수정 대상을 가리킵니다.

- **렌타 히어로용 QA2를 쓰고 있다면** 앱을 삭제하지 말고 업데이트하세요. 같은 패키지와 서명을 사용해 기존 설정과 세이브를 유지합니다.
- **QA1, FFII QA, Spikeout KR 또는 공식 앱을 쓴다면** QA2가 별도 설치됩니다. 원래 앱의 Xbox 하드 디스크 메뉴에서 일반 세이브를 ZIP으로 내보내고 QA2로 가져오세요. 같은 슬롯은 교체되므로 먼저 백업하고, 새 앱에서 불러오기를 확인할 때까지 기존 앱을 보관하세요.
- hakuX 1.3.0 기반 비공식 테스트판입니다. ARM64 Android 9 이상과 Vulkan 지원 GPU가 필요합니다. 기존 드라이버 설정을 유지하며 Turnip을 자동 설치하지 않습니다. 기기에 따라 별도 호환 드라이버가 필요할 수 있습니다.

령 II 촬영 화면 백화, 귀무자 배경 가림, 렌타 히어로 부팅 문제와 스파이크아웃 실행 파일 로드 제한 수정을 유지했습니다. 이번에는 스파이크아웃의 동영상 대사를 양쪽으로 출력하고 트레이닝에서 캐릭터 교체 중 종료되는 문제를 수정했습니다.

패키지는 `com.rfandango.haku_x.integratedqa`, 버전은 `1.3.0-integrated-qa2-spike09`입니다. 초기 동작을 확인한 환경은 Android 13, Adreno 740, Turnip Gen8 V38입니다. QA2는 디버깅이 가능한 테스트 빌드입니다. 신뢰하는 기기에서 사용하고 개인정보가 들어 있는 전체 백업은 공개하지 마세요.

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
