"""Turn photos of highlighted notes into enhanced copies and review sheets."""

import argparse
import json
import sys
from pathlib import Path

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
        description="Make enhanced copies and review sheets from highlighted notes."
    )
    parser.add_argument(
        "photo",
        help="path to a photo or a folder containing photos",
    )
    parser.add_argument(
        "--out", default="output",
        help="folder for the results (default: output)",
    )
    parser.add_argument(
        "--margin", type=int, default=10,
        help="extra pixels kept around each highlight (default: 10)",
    )
    parser.add_argument(
        "--json", action="store_true",
        help="also save a summary to result.json, including highlight boxes",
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

    image = load_image(photo)
    boxes = find_highlights(image)
    enhanced = enhance_document(image)
    enhanced_path = out / "enhanced.png"
    enhanced.save(enhanced_path)

    if not boxes:
        return {
            "enhanced": str(enhanced_path),
            "review": None,
            "count": 0,
            "boxes": [],
        }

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
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return str(path)


def make_reviews_in_folder(folder, out_dir="output", margin=10, save_json=False):
    """Process every supported photo in a folder.

    Each photo gets its own output directory named after its filename.
    """
    folder = Path(folder)
    photos = sorted(
        (p for p in folder.iterdir()
         if p.is_file() and p.suffix.lower() in PHOTO_TYPES),
        key=lambda p: p.name.lower(),
    )

    if not photos:
        print("No supported photos found in the folder.")
        return 0

    for photo in photos:
        photo_out = Path(out_dir) / photo.name
        try:
            result = make_review(photo, photo_out, margin)
        except (FileNotFoundError, ValueError) as e:
            print(f"Error processing {photo.name}: {e}", file=sys.stderr)
            continue

        print(f"Processed: {photo.name}")
        print(f"  Saved enhanced image: {result['enhanced']}")

        if result["review"] is None:
            print("  No yellow highlights found.")
        else:
            print(f"  Found {result['count']} highlight(s).")
            print(f"  Saved review sheet: {result['review']}")

        if save_json:
            print(
                f"  Saved summary: "
                f"{save_result_json(photo, result, photo_out)}"
            )

    print(f"Finished processing {len(photos)} photo(s).")
    return 0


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
