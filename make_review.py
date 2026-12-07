
"""Turn one photo or a folder of photos into enhanced copies and review sheets."""

import argparse
import json
import sys
from pathlib import Path

# Import image-processing functions from the team11-project library
from hilite import (
    crop_regions,
    enhance_document,
    find_highlights,
    load_image,
    make_review_sheet,
)

PHOTO_TYPES = (".jpg", ".jpeg", ".png")


def parse_args(argv=None):
    """Read the photo path and options from the command line."""
    parser = argparse.ArgumentParser(
        description="Make enhanced copies and review sheets from photos."
    )
    parser.add_argument(
        "photo",
        help="path to a photo, or a folder of photos"
    )
    parser.add_argument(
        "--out",
        default="output",
        help="folder for the results (default: output)"
    )
    parser.add_argument(
        "--margin",
        type=int,
        default=10,
        help="extra pixels kept around each highlight (default: 10)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="also save a summary to result.json"
    )

    args = parser.parse_args(argv)

    if args.margin < 0:
        parser.error("--margin must be 0 or more")

    return args


def make_review(photo, out_dir="output", margin=10):
    """Process one photo and save the enhanced image and review sheet."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    # 1. Open the original photo
    image = load_image(photo)

    # 2. Find highlighted regions in the original image
    boxes = find_highlights(image)

    # 3. Create the enhanced image
    enhanced = enhance_document(image)
    enhanced_path = out / "enhanced.png"
    enhanced.save(enhanced_path)

    # If there are no highlights, only save the enhanced image
    if not boxes:
        return {
            "enhanced": str(enhanced_path),
            "review": None,
            "count": 0,
            "boxes": [],
        }

    # 4. Crop highlighted regions
    crops = crop_regions(enhanced, boxes, margin=margin)

    # 5. Create the review sheet
    review_path = make_review_sheet(crops, out / "review.png")

    return {
        "enhanced": str(enhanced_path),
        "review": review_path,
        "count": len(boxes),
        "boxes": boxes,
    }


def make_reviews_in_folder(folder, out_dir="output", margin=10):
    """Process every supported photo in a folder.

    Each photo gets its own output directory.
    """
    photos = sorted(
        p for p in Path(folder).iterdir()
        if p.is_file() and p.suffix.lower() in PHOTO_TYPES
    )

    results = {}

    for photo in photos:
        photo_out = Path(out_dir) / photo.stem

        results[photo.name] = make_review(
            str(photo),
            photo_out,
            margin
        )

    return results


def save_result_json(photo, result, out_dir):
    """Save the result of make_review as out_dir/result.json."""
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
        encoding="utf-8"
    )

    return str(path)


def main(argv=None):
    """Command-line entry point. Returns the exit code."""
    args = parse_args(argv)

    # Check whether the input is a folder
    if Path(args.photo).is_dir():
        results = make_reviews_in_folder(
            args.photo,
            args.out,
            args.margin
        )

        for name, result in results.items():
            output_dir = Path(result["enhanced"]).parent

            print(
                f"{name}: {result['count']} highlight(s) "
                f"-> {output_dir}"
            )

        print(f"Processed {len(results)} photo(s).")
        return 0

    # Existing single-photo processing
    try:
        result = make_review(
            args.photo,
            args.out,
            args.margin
        )

    except FileNotFoundError:
        print(
            f"Error: file not found: {args.photo}",
            file=sys.stderr
        )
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
        print(
            f"Saved summary: "
            f"{save_result_json(args.photo, result, args.out)}"
        )

    return 0


if __name__ == "__main__":
    sys.exit(main())

