
import json

import pytest
from PIL import Image

from make_review import make_review, parse_args, main


def test_make_review_without_highlights(tmp_path, monkeypatch):
    image = Image.new("RGB", (100, 100), "white")

    monkeypatch.setattr("make_review.load_image", lambda photo: image)
    monkeypatch.setattr("make_review.find_highlights", lambda img: [])
    monkeypatch.setattr("make_review.enhance_document", lambda img: img)

    result = make_review("sample.jpg", tmp_path)

    assert result["count"] == 0
    assert result["review"] is None
    assert (tmp_path / "enhanced.png").exists()
    assert not (tmp_path / "review.png").exists()


def test_make_review_with_highlights(tmp_path, monkeypatch):
    image = Image.new("RGB", (100, 100), "white")
    boxes = [(10, 10, 30, 30)]

    monkeypatch.setattr("make_review.load_image", lambda photo: image)
    monkeypatch.setattr("make_review.find_highlights", lambda img: boxes)
    monkeypatch.setattr("make_review.enhance_document", lambda img: img)
    monkeypatch.setattr(
        "make_review.crop_regions",
        lambda img, found, margin: [Image.new("RGB", (20, 20), "yellow")],
    )

    def fake_make_review_sheet(crops, path):
        path.write_text("mock review")
        return str(path)

    monkeypatch.setattr("make_review.make_review_sheet", fake_make_review_sheet)

    result = make_review("sample.jpg", tmp_path)

    assert result["count"] == 1
    assert result["review"] is not None
    assert (tmp_path / "enhanced.png").exists()
    assert (tmp_path / "review.png").exists()


def test_missing_photo(tmp_path, monkeypatch):
    def raise_missing(photo):
        raise FileNotFoundError(photo)

    monkeypatch.setattr("make_review.load_image", raise_missing)

    with pytest.raises(FileNotFoundError):
        make_review("missing.jpg", tmp_path)


def test_negative_margin():
    with pytest.raises(SystemExit):
        parse_args(["sample.jpg", "--margin", "-1"])


def test_main_missing_photo(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(
        "make_review.make_review",
        lambda *args: (_ for _ in ()).throw(FileNotFoundError()),
    )

    result = main(["missing.jpg", "--out", str(tmp_path)])
    captured = capsys.readouterr()

    assert result == 1
    assert "Error: file not found" in captured.err


def save_yellow_page(path, highlights=()):
    """Save a white page with yellow highlight boxes."""
    page = Image.new("RGB", (400, 300), "white")

    for box in highlights:
        page.paste((255, 240, 60), box)

    page.save(path)
    return path


def mock_image_processing(monkeypatch):
    """Mock hilite functions so CLI tests do not depend on unfinished code."""

    monkeypatch.setattr("make_review.load_image", lambda photo: Image.open(photo).convert("RGB"))

    def fake_find_highlights(image):
        # Test images with yellow regions are treated as highlighted.
        pixels = image.load()
        boxes = []

        for y in range(image.height):
            for x in range(image.width):
                r, g, b = pixels[x, y][:3]
                if r > 200 and g > 200 and b < 150:
                    boxes.append((x, y, x + 1, y + 1))

        if not boxes:
            return []

        return [(min(b[0] for b in boxes), min(b[1] for b in boxes),
                 max(b[2] for b in boxes), max(b[3] for b in boxes))]

    monkeypatch.setattr("make_review.find_highlights", fake_find_highlights)
    monkeypatch.setattr("make_review.enhance_document", lambda img: img)
    monkeypatch.setattr(
        "make_review.crop_regions",
        lambda img, boxes, margin: [Image.new("RGB", (20, 20), "yellow")],
    )

    def fake_make_review_sheet(crops, path):
        path.write_text("mock review")
        return str(path)

    monkeypatch.setattr("make_review.make_review_sheet", fake_make_review_sheet)


def test_folder_makes_results_per_photo(tmp_path, monkeypatch):
    mock_image_processing(monkeypatch)

    photos = tmp_path / "photos"
    photos.mkdir()

    save_yellow_page(photos / "a.png", [(50, 100, 200, 120)])
    save_yellow_page(photos / "b.jpg")
    (photos / "memo.txt").write_text("not a photo")

    out = tmp_path / "output"

    assert main([str(photos), "--out", str(out)]) == 0
    assert (out / "a.png" / "review.png").exists()
    assert (out / "b.jpg" / "enhanced.png").exists()
    assert not (out / "memo.txt").exists()


def test_json_saves_boxes(tmp_path, monkeypatch):
    mock_image_processing(monkeypatch)

    photo = save_yellow_page(tmp_path / "notes.png", [(50, 100, 200, 120)])
    out = tmp_path / "output"

    assert main([str(photo), "--out", str(out), "--json"]) == 0

    data = json.loads((out / "result.json").read_text(encoding="utf-8"))

    assert data["count"] == 1
    assert len(data["boxes"]) == 1


def test_json_without_highlights(tmp_path, monkeypatch):
    mock_image_processing(monkeypatch)

    photo = save_yellow_page(tmp_path / "blank.png")
    out = tmp_path / "output"

    assert main([str(photo), "--out", str(out), "--json"]) == 0

    data = json.loads((out / "result.json").read_text(encoding="utf-8"))

    assert data["count"] == 0
    assert data["boxes"] == []
    assert data["review"] is None

