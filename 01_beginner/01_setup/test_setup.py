from tools.loader import load

ex = load(__file__)


def test_hello_world():
    assert ex.hello_world() == "Hello, World!"


def test_hello_world_has_no_extra_spaces():
    assert ex.hello_world().strip() == ex.hello_world()


def test_run_command():
    assert ex.run_command() == "python hello.py"


def test_file_extension():
    assert ex.file_extension() == ".py"


def test_two_lines():
    assert ex.two_lines() == "Line one\nLine two"


def test_two_lines_has_one_new_line():
    assert ex.two_lines().count("\n") == 1


def test_quote_text():
    assert ex.quote_text() == 'She said "hi"'


def test_comment_line():
    assert ex.comment_line() == "# My first program"


def test_windows_path():
    assert ex.windows_path() == "C:\\Users\\me"


def test_windows_path_has_two_backslashes():
    assert ex.windows_path().count("\\") == 2


def test_ascii_box():
    assert ex.ascii_box() == "+---+\n| P |\n+---+"


def test_ascii_box_has_no_trailing_new_line():
    assert not ex.ascii_box().endswith("\n")
