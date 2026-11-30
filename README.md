# 11-applications

# hilite 웹앱

이 저장소(`11-applications`)는 **hilite 웹앱을 실행하고 사용하는 곳**입니다. Streamlit 앱을 실행한 뒤 브라우저에서 필기 사진을 업로드하면, 보정한 전체 사진과 노란 형광펜 부분을 모은 복습용 이미지를 확인하고 다운로드할 수 있습니다.

이미지 처리 기능의 소스 코드는 [team11-project](https://github.com/11-ERICA/team11-project)에서 개발하고 테스트합니다. 이 저장소의 웹앱은 그곳에서 만든 Python 패키지 `hilite`를 가져와 실행합니다.

## 1. What it does

`hilite` 웹앱은 노란 형광펜 표시가 있는 필기나 유인물 컬러 사진 한 장을 받아 이미지 두 장을 보여줍니다.

1. **보정한 전체 문서**: 밝기와 대비를 조절해 글씨를 읽기 쉽게 만든 이미지
2. **복습용 이미지**: 노란 형광펜으로 표시한 부분을 여백과 함께 잘라, 원본에 나온 순서대로 위에서 아래로 붙인 이미지

사진을 올리면 원본을 미리 볼 수 있고, 처리 결과는 각각 이미지 파일로 다운로드할 수 있습니다. 노란 형광펜이 없는 사진에는 보정한 전체 문서와 안내 문구를 표시합니다.

## 2. Installation

Python 3.10 이상을 기준으로 개발합니다. 웹앱을 실행하려면 Streamlit과 `team11-project`에서 제공하는 `hilite` 패키지가 필요합니다.

설치에 필요한 패키지와 명령은 기본 앱을 구현한 뒤 `requirements.txt`와 이 문서에 추가할 예정입니다.

## 3. Quick start

웹앱은 현재 개발 중입니다. 기본 기능 구현 후에는 **이 저장소(`11-applications`)의 폴더에서** 아래 명령으로 웹앱을 실행할 예정입니다.

```bash
streamlit run app.py
```

1. 터미널에 표시된 주소를 브라우저에서 엽니다.
2. 필기 사진 한 장을 업로드하고 원본을 확인합니다.
3. **복습 이미지 만들기** 버튼을 누릅니다.
4. 보정한 전체 문서와 복습용 이미지를 확인하고 필요한 결과를 다운로드합니다.

## 4. Dependencies

| **패키지** | **용도** |
| --- | --- |
| `streamlit` | 웹앱 실행, 사진 업로드, 원본 미리보기, 결과 표시 및 다운로드 |
| `hilite` | 사진 읽기, 형광펜 탐지, 문서 보정, 영역 자르기 및 복습용 이미지 생성 |

## 5. Tests

이 저장소에서는 `hilite`를 호출한 결과가 웹앱에서 올바르게 표시되고 다운로드되는지 확인합니다.

- 노란 형광펜이 있는 사진을 올리면 보정 이미지와 복습용 이미지가 모두 표시되는지 확인합니다.
- 노란 형광펜이 없는 사진을 올리면 보정 이미지와 안내 문구가 표시되는지 확인합니다.
- 읽을 수 없는 이미지 파일을 올리면 오류 안내가 표시되는지 확인합니다.
- 화면에 표시된 결과를 각각 이미지 파일로 다운로드할 수 있는지 확인합니다.

이미지 처리 함수별 테스트는 [team11-project의 테스트 폴더](https://github.com/11-ERICA/team11-project/tree/main/tests)에서 관리합니다.

## 6. Documentation

웹앱 설치 및 실행 방법은 이 문서의 **Installation**과 **Quick start**에 정리합니다. 이미지 처리 함수의 소스 코드와 사용법은 아래에서 확인할 수 있습니다.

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

웹앱 작업은 사진 업로드 및 미리보기, `hilite` 함수 연결, 결과 표시, 다운로드, 오류 처리 및 테스트로 나누어 진행합니다. 각 작업의 담당자는 해당 이슈에 기록합니다.

함께 일하는 규칙은 [팀 협업 규칙](https://github.com/11-ERICA/team11-project/blob/main/docs/team-rules.md)을 참고하세요.

**AI 사용**은 각 PR의 `AI use` 항목에 기록합니다. 사용한 도구와 적용한 부분, 사용 방식, 직접 수정하거나 확인한 내용을 적습니다.

## 9. License

이미지 처리 패키지 `hilite`에는 [MIT 라이선스](https://github.com/11-ERICA/team11-project/blob/main/LICENSE)가 적용됩니다. 웹앱의 라이선스는 이 저장소에 `LICENSE` 파일을 추가할 때 안내합니다.
