import pytest

from make_review import main


def test_version_prints_installed_hilite_version_without_photo(capsys, monkeypatch):
    def installed_version(package_name):
        assert package_name == "hilite"
        return "1.2.3"

    monkeypatch.setattr("make_review.version", installed_version)

    with pytest.raises(SystemExit) as result:
        main(["--version"])

    assert result.value.code == 0
    assert capsys.readouterr().out == "hilite 1.2.3\n"
