"""Turn one photo of highlighted notes into an enhanced copy and a review sheet."""

import argparse
import json
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

# 처리 코드는 여기 없음. 라이브러리(team11-project)에서 가져다 쓰기만 함
from hilite import (
    crop_regions,
    enhance_document,
    find_highlights,
    load_image,
    make_review_sheet,
)

PHOTO_TYPES = {".jpg", ".jpeg", ".png"}


def parse_args(argv=None):
    """Read the photo path and options from the command line.

    Args:
        argv (list[str] | None): Command-line words. ``None`` means
            ``sys.argv[1:]``.

    Returns:
        args (argparse.Namespace): ``photo``, ``out`` and ``margin``.
    """
    parser = argparse.ArgumentParser(
        description="Make an enhanced copy and a review sheet from a photo of highlighted notes."
    )
    parser.add_argument(
        "photo",
        help="path to a photo or a folder containing photos",
    )
    parser.add_argument("--out", default="output", help="folder for the results (default: output)")
    parser.add_argument(
        "--margin", type=int, default=10,
        help="extra pixels kept around each highlight (default: 10)",
    )
    parser.add_argument("--json", action="store_true", help="also save a summary to result.json")
    try:
        hilite_version = version("hilite")
    except PackageNotFoundError:
        hilite_version = "unknown"
    parser.add_argument(
        "--version", action="version", version=f"hilite {hilite_version}",
        help="show the installed hilite version and exit",
    )
    args = parser.parse_args(argv)
    if args.margin < 0:
        parser.error("--margin must be 0 or more")
    return args


def make_review(photo, out_dir="output", margin=10):
    """Run the five hilite functions on one photo and save the results.

    Args:
        photo (str): Path to the photo.
        out_dir (str): Folder where the results are saved. It is created
            if it does not exist.
        margin (int): Extra pixels kept around each highlight.

    Returns:
        result (dict): ``enhanced`` (str), ``review`` (str or None),
            ``count`` (int, number of highlights found) and ``boxes``
            (list of (left, top, right, bottom) tuples, one per highlight).

    Raises:
        FileNotFoundError: If the photo does not exist.
        ValueError: If the photo cannot be opened or ``margin`` is negative.
    """
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    # 1) 사진 열기
    image = load_image(photo)
    # 2) 형광펜 위치는 '원본'에서 찾음 (보정하면 노란색이 달라질 수 있어서)
    boxes = find_highlights(image)
    # 3) 보정본 만들기 — 크기가 그대로라서 2)의 좌표를 그대로 쓸 수 있음
    enhanced = enhance_document(image)
    enhanced_path = out / "enhanced.png"
    enhanced.save(enhanced_path)

    # 형광펜이 없으면 보정본만 저장하고 끝 (make_review_sheet는 빈 목록이면 오류)
    if not boxes:
        return {"enhanced": str(enhanced_path), "review": None, "count": 0, "boxes": []}

    # 4) 보정본에서 형광펜 부분 잘라내기 → 5) 위→아래로 붙여 저장
    crops = crop_regions(enhanced, boxes, margin=margin)
    review_path = make_review_sheet(crops, out / "review.png")
    return {
        "enhanced": str(enhanced_path),
        "review": review_path,
        "count": len(boxes),
        "boxes": boxes,
    }


def save_result_json(photo, result, out_dir):
    """Save the result of make_review as out_dir/result.json.

    Args:
        photo (str): Path to the photo.
        result (dict): The dict returned by ``make_review``.
        out_dir (str): Folder where result.json is saved.

    Returns:
        path (str): Path to the saved JSON file.
    """
    data = {
        "photo": str(photo),
        "count": result["count"],
        "boxes": [list(box) for box in result["boxes"]],
        "enhanced": result["enhanced"],
        "review": result["review"],
    }
    path = Path(out_dir) / "result.json"
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return str(path)


def make_reviews_in_folder(folder, out_dir="output", margin=10, save_json=False):
    """Process every supported photo in a folder.

    Args:
        folder (str): Folder containing photos to process.
        out_dir (str): Parent folder for the per-photo result folders.
        margin (int): Extra pixels kept around each highlight.
        save_json (bool): Whether to save a result.json for each photo.

    Returns:
        exit_code (int): 1 if any photo failed, otherwise 0.
    """
    folder = Path(folder)
    photos = sorted(
        (
            p for p in folder.iterdir()
            if p.is_file() and p.suffix.lower() in PHOTO_TYPES
        ),
        key=lambda p: p.name.lower(),
    )

    if not photos:
        print("No supported photos found in the folder.")
        return 0

    success_count = 0
    failure_count = 0

    for photo in photos:
        photo_out = Path(out_dir) / photo.name
        try:
            result = make_review(photo, photo_out, margin)
            if save_json:
                json_path = save_result_json(photo, result, photo_out)
        except (FileNotFoundError, ValueError, OSError) as e:
            print(f"Error processing {photo.name}: {e}", file=sys.stderr)
            failure_count += 1
            continue

        success_count += 1
        print(f"Processed: {photo.name}")
        print(f"  Saved enhanced image: {result['enhanced']}")

        if result["review"] is None:
            print("  No yellow highlights found.")
        else:
            print(f"  Found {result['count']} highlight(s).")
            print(f"  Saved review sheet: {result['review']}")

        if save_json:
            print(f"  Saved summary: {json_path}")

    print(f"Successfully processed: {success_count}")
    print(f"Failed to process: {failure_count}")

    return 1 if failure_count else 0


def main(argv=None):
    """Command-line entry point. Returns the exit code."""
    args = parse_args(argv)

    if Path(args.photo).is_dir():
        return make_reviews_in_folder(
            args.photo, args.out, args.margin, args.json
        )

    try:
        result = make_review(args.photo, args.out, args.margin)
    except FileNotFoundError:
        print(f"Error: file not found: {args.photo}", file=sys.stderr)
        return 1
    except ValueError as e:
        # 이미지가 아닌 파일, 음수 margin 등
        print(f"Error: {e}", file=sys.stderr)
        return 1

    print(f"Saved enhanced image: {result['enhanced']}")
    if result["review"] is None:
        print("No yellow highlights found, so no review sheet was made.")
    else:
        print(f"Found {result['count']} highlight(s).")
        print(f"Saved review sheet: {result['review']}")
    if args.json:
        print(f"Saved summary: {save_result_json(args.photo, result, args.out)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
