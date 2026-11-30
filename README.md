# 11-applications

# hilite CLI

필기 사진을 터미널에서 처리해 읽기 좋게 보정한 전체 사진과 노란 형광펜 부분을 모은 복습용 이미지를 만드는 프로그램입니다.

이 저장소(`11-applications`)에서는 사진 파일 경로를 받아 `hilite`를 실행하고 결과를 저장하는 명령줄 프로그램을 개발합니다. 사진 읽기, 형광펜 탐지, 문서 보정, 영역 자르기, 복습용 이미지 생성 함수는 [team11-project](https://github.com/11-ERICA/team11-project)에서 개발하고 테스트합니다.

## 1. What it does

노란 형광펜 표시가 있는 필기나 유인물 컬러 사진 한 장을 입력받아 다음 두 파일을 생성할 예정입니다.

1. **보정한 전체 문서 (`enhanced.png`)**  
   밝기와 대비를 조절해 글씨를 읽기 쉽게 만든 이미지입니다.
2. **복습용 이미지 (`review.png`)**  
   노란 형광펜으로 표시한 부분을 여백과 함께 자르고, 원본에 나온 순서대로 위에서 아래로 붙인 이미지입니다.

노란 형광펜이 없는 사진은 보정한 전체 문서만 저장하고 터미널에 안내 메시지를 표시할 예정입니다.

## 2. Installation

Python 3.10 이상을 기준으로 개발합니다. 실행에 필요한 `hilite` 패키지는 `team11-project`에서 제공합니다.

실행 스크립트 구현 후 이 저장소를 내려받는 방법과 의존성 설치 명령을 이 문서에 추가할 예정입니다.

## 3. Quick start

아래는 첫 버전에서 지원할 실행 예시입니다. 현재 실행 스크립트 `main.py`는 개발 예정입니다.

`11-applications` 폴더에서 입력 사진의 경로를 지정해 실행합니다. 아래 예시는 같은 폴더에 `notes.jpg`가 있는 경우입니다.

```bash
python main.py notes.jpg
```

처리가 끝나면 터미널에 결과 파일의 저장 위치를 표시합니다. 저장된 `enhanced.png`와 `review.png`는 이미지 뷰어에서 열 수 있습니다.

## 4. Dependencies

| **패키지** | **용도** |
| --- | --- |
| `hilite` | 사진 읽기, 형광펜 탐지, 문서 보정, 영역 자르기 및 복습용 이미지 생성 |

## 5. Tests

실행 스크립트를 구현한 뒤 다음 동작을 확인할 예정입니다.

- 노란 형광펜이 있는 사진을 입력하면 `enhanced.png`와 `review.png`가 생성되는지 확인합니다.
- 노란 형광펜이 없는 사진을 입력하면 `enhanced.png`가 생성되고 터미널에 안내 메시지가 표시되는지 확인합니다.
- 존재하지 않는 파일 경로나 이미지로 읽을 수 없는 파일을 입력하면 원인을 알 수 있는 오류 메시지가 표시되는지 확인합니다.

이미지 처리 함수별 테스트는 [team11-project의 테스트 폴더](https://github.com/11-ERICA/team11-project/tree/main/tests)에서 관리합니다.

## 6. Documentation

이 문서에는 터미널에서 프로그램을 설치하고 실행하는 방법을 정리합니다. 이미지 처리 코드와 함수별 사용법은 아래에서 확인할 수 있습니다.

- [이미지 처리 코드 저장소](https://github.com/11-ERICA/team11-project)
- [함수별 설명(API)](https://11-erica.github.io/team11-project/api/)

## 7. Release

첫 버전 개발 중입니다.

## 8. Team

| **이름** | **GitHub** |
| --- | --- |
| 뭉흐오르길우수흐자르갈 | [@Usukhjargal111](https://github.com/Usukhjargal111) |
| 빌구대이 | [@oblgudei-spec](https://github.com/oblgudei-spec) |
| 윤정민 | [@yj-min-i](https://github.com/yj-min-i) |
| 송지우 | [@songsongjiwoo](https://github.com/songsongjiwoo) |
| 심여진 | [@yeojin1115-eng](https://github.com/yeojin1115-eng) |

실행 명령과 입력 경로 처리, `hilite` 함수 연결, 결과 저장, 오류 안내, 테스트를 나누어 진행합니다. 담당자는 각 작업 이슈에 기록합니다.

함께 일하는 규칙은 [팀 협업 규칙](https://github.com/11-ERICA/team11-project/blob/main/docs/team-rules.md)을 참고하세요.

**AI 사용**은 각 PR의 `AI use` 항목에 기록합니다. 사용한 도구와 적용한 부분, 사용 방식, 직접 수정하거나 확인한 내용을 적습니다.

## 9. License

MIT 라이선스입니다. [LICENSE](./LICENSE)를 참고하세요.
