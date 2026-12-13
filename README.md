# 11-applications (hilite CLI)

필기 사진을 터미널에서 처리해 읽기 좋게 보정한 전체 사진과 노란 형광펜 부분을 모은 복습용 이미지를 만드는 프로그램입니다.

`11-applications`는 사용자가 사진 경로를 입력해 `hilite`를 실행하고 결과를 파일로 저장하는 곳입니다. 사진 읽기, 형광펜 탐지, 문서 보정, 영역 자르기, 복습용 이미지 생성 함수의 코드는 [team11-project](https://github.com/11-ERICA/team11-project)에서 개발하고 테스트합니다.

## 1. What it does

노란 형광펜 표시가 있는 필기나 유인물 컬러 사진 한 장 또는 사진이 들어 있는 폴더를 입력받아 사진마다 다음 두 파일을 생성합니다.

1. **보정한 전체 문서 (`output/enhanced.png`)**  
   밝기와 대비를 조절해 글씨를 읽기 쉽게 만든 이미지입니다.
2. **복습용 이미지 (`output/review.png`)**  
   노란 형광펜으로 표시한 곳을 여백과 함께 잘라, 원본에 나온 순서대로 위에서 아래로 붙인 이미지입니다.

노란 형광펜 표시를 찾지 못하면 보정한 전체 문서만 저장하고 터미널에 안내 메시지를 표시합니다.

## 2. Installation

Python 3.10 이상이 필요합니다. 저장소를 내려받고 가상환경을 만든 뒤 의존성을 설치합니다.

```bash
git clone https://github.com/11-ERICA/11-applications.git
cd 11-applications
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

이 명령은 TestPyPI에서 `hilite==0.2.0`을 설치합니다. 설치된 버전은 `python make_review.py --version`으로 확인할 수 있고, `hilite 0.2.0`이 나와야 합니다.

## 3. Quick start

저장소 루트에서 예시 필기 사진을 처리합니다.

```bash
python make_review.py examples/notes.jpg --out examples/output_sample --margin 20
```

- `--out`: 결과를 저장할 폴더 (기본값 `output`)
- `--margin`: 형광펜 영역 둘레에 남길 여백 픽셀 수 (기본값 10)
- `--json`: 찾은 형광펜 영역의 개수와 좌표를 `result.json`으로도 저장

실행하면 터미널에 찾은 형광펜 개수가 나오고, `examples/output_sample/enhanced.png`와 `examples/output_sample/review.png`가 생깁니다. 형광펜이 없는 사진에서는 `review.png` 없이 `enhanced.png`만 저장됩니다.

```text
Saved enhanced image: examples/output_sample/enhanced.png
Found 8 highlight(s).
Saved review sheet: examples/output_sample/review.png
```

| 입력 | 보정본 | 복습용 이미지 |
| --- | --- | --- |
| ![입력 사진](examples/notes.jpg) | ![보정본](examples/output_sample/enhanced.png) | ![복습용 이미지](examples/output_sample/review.png) |

### 폴더 안의 사진 처리하기

폴더에 있는 여러 사진을 한 번에 처리할 수 있습니다.

지원 형식은 `.jpg`, `.jpeg`, `.png`이며, 파일 이름순으로 처리합니다. 각 사진의 결과는 `output/<파일명과 확장자>/` 폴더에 저장됩니다. 예를 들어 `notes_01.jpg`의 결과는 `output/notes_01.jpg/`에 저장됩니다.

저장소의 `examples/demo_notes` 폴더에는 형광펜을 2줄, 3줄 칠한 예시 필기 사진 2장이 들어 있습니다.

```bash
python make_review.py examples/demo_notes --out output
```

`--json` 옵션을 추가하면 각 사진의 처리 결과를 결과 폴더의 `result.json`에 저장합니다.

```bash
python make_review.py examples/demo_notes --out output --json
```

```text
Processed: notes_01.jpg
  Saved enhanced image: output/notes_01.jpg/enhanced.png
  Found 2 highlight(s).
  Saved review sheet: output/notes_01.jpg/review.png
  Saved summary: output/notes_01.jpg/result.json
Processed: notes_02.jpg
  Saved enhanced image: output/notes_02.jpg/enhanced.png
  Found 3 highlight(s).
  Saved review sheet: output/notes_02.jpg/review.png
  Saved summary: output/notes_02.jpg/result.json
Successfully processed: 2
Failed to process: 0
```

## 4. Dependencies

| **패키지** | **용도** |
| --- | --- |
| `hilite==0.2.0` (TestPyPI) | 사진 읽기, 형광펜 탐지, 문서 보정, 영역 자르기 및 복습용 이미지 생성 |

## 5. Tests

저장소 루트에서 테스트를 실행합니다.

```bash
python -m pip install pytest
python -m pytest
```

테스트는 다음 동작을 확인합니다.

- 노란 형광펜이 있는 사진을 입력하면 `enhanced.png`와 `review.png`가 생성됩니다.
- 노란 형광펜이 없는 사진을 입력하면 `enhanced.png`만 저장되고 `review.png`는 생성되지 않습니다.
- 존재하지 않는 경로를 입력하면 `Error: file not found`가 표시되고 종료 코드 1로 끝납니다.
- `--margin`에 음수를 넣으면 오류로 종료됩니다.
- 사진 한 장에 `--json`을 붙이면 `result.json`에 형광펜 개수와 좌표가 저장됩니다.
- 폴더를 입력하면 사진별 결과 폴더가 각각 만들어지고, 사진이 아닌 파일은 건너뜁니다.

이미지 처리 함수별 테스트는 [team11-project의 테스트 폴더](https://github.com/11-ERICA/team11-project/tree/main/tests)에서 관리합니다.

## 6. Documentation

터미널에서 프로그램을 설치하고 실행하는 방법은 이 문서에서 확인할 수 있습니다. 이미지 처리 코드와 함수별 사용법은 아래에 정리되어 있습니다.

- [이미지 처리 코드 저장소](https://github.com/11-ERICA/team11-project)
- [함수별 설명(API)](https://11-erica.github.io/team11-project/api/)

## 7. Release

이 앱은 [hilite v0.2.0](https://github.com/11-ERICA/team11-project/releases/tag/v0.2.0)을 사용합니다.

## 8. Team

| **이름** | **GitHub** |
| --- | --- |
| 뭉흐오르길우수흐자르갈 | [@Usukhjargal111](https://github.com/Usukhjargal111) |
| 빌구대이 | [@oblgudei-spec](https://github.com/oblgudei-spec) |
| 윤정민 | [@yj-min-i](https://github.com/yj-min-i) |
| 송지우 | [@songsongjiwoo](https://github.com/songsongjiwoo) |
| 심여진 | [@yeojin1115-eng](https://github.com/yeojin1115-eng) |

함께 일하는 규칙은 [팀 협업 규칙](https://github.com/11-ERICA/team11-project/blob/main/docs/team-rules.md)을 참고하세요.

**AI 사용**은 각 PR의 `AI use` 항목에 기록합니다. 사용한 도구와 적용한 부분, 사용 방식, 직접 수정하거나 확인한 내용을 적습니다.

## 9. License

MIT 라이선스입니다. [LICENSE](./LICENSE)를 참고하세요.
