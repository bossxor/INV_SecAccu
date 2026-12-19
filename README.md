# SecAccu (INV_SecAccu)

서버 시간 기반 오버레이 시계 · 지정 시각 알람 · 자동 클릭 Android 앱 (디버그 빌드).

## 앱 정보

| 항목 | 값 |
|------|-----|
| 패키지명 | `com.secaccu.clock.debug` |
| 디코딩한 원본의 내부 버전 | 1.0.0-debug (versionCode: 1) |
| minSdk | 26 |
| targetSdk | 34 |
| 저장소 | **Public** — https://github.com/bossxor/INV_SecAccu |
| 다른 작업물 | https://bossxor.github.io/works-dashboard/ |
| 배포 태그 | [v1.2.2](https://github.com/bossxor/INV_SecAccu/releases/tag/v1.2.2) |

## 다운로드 (지인 공유용)

로그인 없이 APK 바로 받기:

**https://github.com/bossxor/INV_SecAccu/releases/download/v1.2.2/SecAccu-signed.apk**

```bash
adb install -r SecAccu-signed.apk
```

## 주요 기능

- **서버시간 동기화** — 티켓팅/NTP 등 시간 서버 선택 후 맞춤
- **오버레이 시계** — 다른 앱 위에 서버 시각 표시 (길게 누르면 앱으로 복귀)
- **접속 시각 지정** — 매시 정각 또는 `13:30`처럼 원하는 시:분 설정
- **접속 알람** — 지정 시각 N초 전부터 초마다 삑, 해당 시각에 큰 알림
- **자동 클릭** — 측정한 RTT로 `지금 누르면 서버에서 정각에 눌리는 시각`(정각 − RTT/2)을 계산해 보여주고, 실제로는 그 시각과 정각의 중간(정각 − RTT/4)에 한 번 탭 (접근성 필요)
- **누르는 시점 선택** — 체크박스로 `정각에 누르기`(정각 그대로) 또는 기본값 RTT/4 앞당겨 누르기 선택
- **위치 지정** — 앱이 숨고 대상 앱 위에 투명 터치층만 표시, 터치한 뒤 손을 떼면 저장하고 앱으로 복귀. 대기 중 초록 원은 대상 앱 위에서 바로 드래그해 옮길 수 있음
- **클릭 기록** — 목표 시각 대비 실제 탭 시각 오차(최근 5건)
- **자동 보조** — 5분 전 알림음, 1분 전 서버시간 자동 재동기화, 접근성·오버레이·배터리·동기화 점검 표시
- **기본 시간 서버** — NOL 티켓, YES24, 멜론티켓, 티켓링크, 쿠팡플레이, 롯데ON (즐겨찾기로 추가 가능)

## 사용 팁

| 동작 | 설명 |
|------|------|
| 오버레이 켜기 | 작은 시계를 띄우고 앱은 백그라운드로 보냄 |
| 오버레이 길게 누르기 | 앱 화면으로 돌아옴 |
| **앱 완전 종료** | 최근 앱 목록에서 SecAccu를 밀어 제거하면 **오버레이 시계 + 클릭 위치 표시**가 함께 사라짐 |
| 앱 종료/뒤로가기 | 자동 클릭도 함께 해제됨 |
| 홈 버튼을 누른 경우 | 오버레이 시계가 항상 자동으로 표시됨 (다른 앱 위에 표시 권한 필요) |

## 프로젝트 구조

폰에서 추출한 APK를 **apktool**로 디컴파일한 프로젝트입니다.

```
SecAccu/
├── SecAccu.apk              # 원본 APK (폰에서 추출)
├── SecAccu-signed.apk       # 서명된 설치용 APK (배포)
├── AndroidManifest.xml
├── apktool.yml
├── res/                     # 리소스
├── smali/ … smali_classes4/ # Dalvik 바이트코드
├── tests/                   # 디코딩한 레이아웃의 접근성 검사
├── original/
└── unknown/
```

## 빌드 · 서명 · 설치

```bash
# 1) apktool 빌드 (UNC면 드라이브 매핑 권장)
apktool b . -o SecAccu-built.apk

# 2) apksigner 서명 (v2/v3 필요)
apksigner sign --ks secaccu-debug.jks --ks-key-alias secaccu \
  --ks-pass pass:android --key-pass pass:android \
  --out SecAccu-signed.apk SecAccu-built.apk

# 3) 설치
adb install -r SecAccu-signed.apk
```

`SecAccu-built.apk`(미서명)는 `.gitignore` 대상입니다. 배포·설치는 **SecAccu-signed.apk**를 사용하세요.

## 리소스 검사

저장소 루트에서 Python 3.9 이상으로 실행합니다.

```bash
python3 tests/test_alarm_lead_accessibility.py
python3 tests/test_favorite_action_targets.py
```

알람 슬라이더의 설명과 즐겨찾기 편집·삭제 버튼의 터치 영역을 XML에서 검사합니다. 이 검사는 배포 APK의 실제 터치·음성 안내나 알람 동작을 검증하지 않습니다.

## 주요 컴포넌트

| 클래스 | 역할 |
|--------|------|
| `MainActivity` | 메인 UI, 동기화·알람·자동클릭 설정 |
| `OverlayClockService` | 오버레이 시계 (`stopWithTask`, 종료 시 UI 정리) |
| `ExactHourAlarm` | 지정/정각 알람 · 경고 진행도 |
| `PressHintFormatter` | 다음 누르기 시각 계산 |
| `AutoClickEngine` / `AutoClickService` | 지정 시각 자동 탭 |
| `AutoClickOverlay` | 클릭 위치 표시 · 위치 지정 UI |
| `AlarmTargetUi` | 접속 시각(정각/시:분) 선택 UI |
| `SecAccuApp` | Application |

## 출처 · 변경 요약

- 집에서 개발한 앱을 ADB로 추출하여 apktool 디컴파일 (2026-09-02)
- 서버시간 맞추기 버튼 가독성 · 시간 서버 칩 그리드 UI
- 접속 시각 지정 + 알람/자동클릭 연동
- 오버레이 `VerifyError` 수정 (render 레지스터 충돌)
- 앱 종료(최근 앱에서 제거) 시 오버레이·클릭 위치 표시 함께 제거 (`onTaskRemoved` / `stopWithTask`)
