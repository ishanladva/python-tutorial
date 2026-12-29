import json

import pytest

from tools.loader import load

ex = load(__file__)


def write(path, text):
    path.write_text(text, encoding="utf-8")


def read(path):
    return path.read_text(encoding="utf-8")


# ---------- save_text and load_text ----------


def test_save_text_creates_file(tmp_path):
    path = tmp_path / "hello.txt"
    ex.save_text(path, "Hi")
    assert read(path) == "Hi"


def test_save_text_replaces_content(tmp_path):
    path = tmp_path / "hello.txt"
    write(path, "old content")
    ex.save_text(path, "new")
    assert read(path) == "new"


def test_save_text_accepts_string_path(tmp_path):
    path = tmp_path / "hello.txt"
    ex.save_text(str(path), "Hi")
    assert read(path) == "Hi"


def test_save_text_unicode(tmp_path):
    path = tmp_path / "unicode.txt"
    ex.save_text(path, "café, naïve, 日本")
    assert read(path) == "café, naïve, 日本"


@pytest.mark.parametrize("text", ["Hi", "", "line 1\nline 2\n", "ünïcödé"])
def test_load_text(tmp_path, text):
    path = tmp_path / "file.txt"
    path.write_bytes(text.encode("utf-8"))
    assert ex.load_text(path) == text


def test_load_text_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        ex.load_text(tmp_path / "missing.txt")


# ---------- count_lines ----------


@pytest.mark.parametrize(
    ("text", "expected"),
    [("a\nb\nc\n", 3), ("", 0), ("one line", 1), ("a\nb", 2), ("\n\n", 2)],
)
def test_count_lines(tmp_path, text, expected):
    path = tmp_path / "lines.txt"
    write(path, text)
    assert ex.count_lines(path) == expected


# ---------- append_line ----------


def test_append_line_creates_file(tmp_path):
    path = tmp_path / "log.txt"
    ex.append_line(path, "started")
    assert read(path) == "started\n"


def test_append_line_keeps_old_content(tmp_path):
    path = tmp_path / "log.txt"
    write(path, "first\n")
    ex.append_line(path, "second")
    ex.append_line(path, "third")
    assert read(path) == "first\nsecond\nthird\n"


# ---------- save_json and load_json ----------


def test_save_json_writes_valid_json(tmp_path):
    path = tmp_path / "data.json"
    data = {"name": "Ana", "skills": ["Python"], "active": True, "boss": None}
    ex.save_json(path, data)
    assert json.loads(read(path)) == data


def test_save_json_is_indented(tmp_path):
    path = tmp_path / "data.json"
    ex.save_json(path, {"a": 1})
    assert read(path) == '{\n  "a": 1\n}'


def test_save_json_list(tmp_path):
    path = tmp_path / "data.json"
    ex.save_json(path, [1, 2, 3])
    assert json.loads(read(path)) == [1, 2, 3]


def test_load_json(tmp_path):
    path = tmp_path / "data.json"
    write(path, '{"name": "Ana", "scores": [1, 2]}')
    assert ex.load_json(path) == {"name": "Ana", "scores": [1, 2]}


def test_load_json_missing_file(tmp_path):
    assert ex.load_json(tmp_path / "missing.json") == {}


def test_json_round_trip(tmp_path):
    path = tmp_path / "data.json"
    data = {"nested": {"list": [1, 2.5, "three", False]}}
    ex.save_json(path, data)
    assert ex.load_json(path) == data


# ---------- read_csv_rows ----------


def test_read_csv_rows(tmp_path):
    path = tmp_path / "people.csv"
    write(path, "name,age\nAna,30\nBen,25\n")
    assert ex.read_csv_rows(path) == [
        {"name": "Ana", "age": "30"},
        {"name": "Ben", "age": "25"},
    ]


def test_read_csv_rows_header_only(tmp_path):
    path = tmp_path / "empty.csv"
    write(path, "name,age\n")
    assert ex.read_csv_rows(path) == []


def test_read_csv_rows_quoted_comma(tmp_path):
    path = tmp_path / "places.csv"
    write(path, 'city,country\n"Washington, D.C.",USA\n')
    assert ex.read_csv_rows(path) == [{"city": "Washington, D.C.", "country": "USA"}]


def test_read_csv_rows_returns_list(tmp_path):
    path = tmp_path / "people.csv"
    write(path, "name\nAna\n")
    assert isinstance(ex.read_csv_rows(path), list)


# ---------- total_by_category ----------


def test_total_by_category(tmp_path):
    path = tmp_path / "expenses.csv"
    write(path, "category,amount\nfood,10.50\ntravel,20\nfood,4.25\n")
    assert ex.total_by_category(path) == {"food": 14.75, "travel": 20.0}


def test_total_by_category_skips_bad_amounts(tmp_path):
    path = tmp_path / "expenses.csv"
    write(path, "category,amount\nfood,abc\nfood,5\nfun,\n")
    assert ex.total_by_category(path) == {"food": 5.0}


def test_total_by_category_extra_columns(tmp_path):
    path = tmp_path / "expenses.csv"
    write(path, "date,category,amount,note\n2026-01-01,rent,1000,Jan\n")
    assert ex.total_by_category(path) == {"rent": 1000.0}


def test_total_by_category_rounds(tmp_path):
    path = tmp_path / "expenses.csv"
    write(path, "category,amount\nx,0.1\nx,0.2\n")
    assert ex.total_by_category(path) == {"x": 0.3}


def test_total_by_category_empty(tmp_path):
    path = tmp_path / "expenses.csv"
    write(path, "category,amount\n")
    assert ex.total_by_category(path) == {}
