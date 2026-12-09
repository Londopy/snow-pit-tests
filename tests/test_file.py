import io
import re
import tomllib
import zipfile

import pytest

MANIFEST = """format = 1
app = "snow-pit-tests"
kind = "pit"
title = "Ridge pit"
app_version = "0.6.0"
created = "2026-12-08T10:00:00Z"
homepage = "https://londo.me/snow-pit-tests/"
"""
PIT = """schema = 1
place = 'Ridge pit'   # a comment
aspect = "N"
slope_angle = 38
signs = ["cracks", "wind"]

[[layer]]
bottom = 20
hardness = "4F"
grain = "DF"
size = 1.5

[[layer]]
bottom = 60
hardness = "P"

[[temperature]]
depth = 0
temp = -9.5

[[temperature]]
depth = 20
temp = -4

[[result]]
time = "2026-12-08T10:30:00.000Z"
line = "ECTP12 down 20"
note = "clean \\"pop\\""
"""


def londopy(manifest=MANIFEST, pit=PIT, extra=()):
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as z:
        z.writestr("londopy.toml", manifest, zipfile.ZIP_STORED)
        if pit is not None:
            z.writestr("pit.toml", pit, zipfile.ZIP_DEFLATED)
        for name, body in extra:
            z.writestr(name, body, zipfile.ZIP_DEFLATED)
    return data.getvalue()


def open_file(page, data, name="pit.londopy"):
    page.set_input_files("#file-pick", {"name": name, "mimeType": "application/octet-stream", "buffer": data})
    page.wait_for_function("document.getElementById('file-msg').textContent !== ''")
    return page.text_content("#file-msg")


def fill_pit(page):
    page.fill("#h-place", "North bowl")
    page.fill("#h-date", "2026-12-08")
    page.fill("#h-slope_angle", "36")
    page.check("#sign-whumpf")
    page.click("#p-example")
    page.fill("#b-depth", "45")
    page.fill("#b-note", "easy")
    page.click("#b-add")
    for i, (depth, temp) in enumerate([(0, -12), (20, -8)]):
        if i:
            page.click("#t-add")
        page.fill(f"#t-d-{i}", str(depth))
        page.fill(f"#t-t-{i}", str(temp))


def save_file(page, tmp_path):
    with page.expect_download() as got:
        page.click("#file-save")
    path = tmp_path / got.value.suggested_filename
    got.value.save_as(path)
    return path


def test_saved_file_is_a_londopy_archive_other_tools_can_read(page, tmp_path):
    fill_pit(page)
    line = page.text_content("#log-list code")
    path = save_file(page, tmp_path)
    assert path.name == "North bowl 2026-12-08.londopy"
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        first, second = z.infolist()
        assert first.filename == "londopy.toml" and first.compress_type == zipfile.ZIP_STORED
        assert second.filename == "pit.toml" and second.compress_type == zipfile.ZIP_DEFLATED
        manifest = tomllib.loads(z.read(first).decode())
        pit = tomllib.loads(z.read(second).decode())
    assert manifest["format"] == 1
    assert manifest["app"] == "snow-pit-tests" and manifest["kind"] == "pit"
    assert manifest["title"] == "North bowl 2026-12-08"
    assert re.fullmatch(r"\d+\.\d+\.\d+", manifest["app_version"])
    assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", manifest["created"])
    assert manifest["homepage"] == "https://londo.me/snow-pit-tests/"
    assert pit["schema"] == 1
    assert pit["place"] == "North bowl" and pit["slope_angle"] == 36 and pit["signs"] == ["whumpf"]
    assert [layer["bottom"] for layer in pit["layer"]] == [15, 45, 48, 85, 120]
    assert pit["layer"][2] == {"bottom": 48, "hardness": "F", "grain": "FC", "size": 2}
    assert pit["temperature"] == [{"depth": 0, "temp": -12}, {"depth": 20, "temp": -8}]
    assert pit["result"][0]["line"] == line and pit["result"][0]["note"] == "easy"


def test_a_saved_pit_opens_again_as_it_was(page, tmp_path):
    fill_pit(page)
    line = page.text_content("#log-list code")
    path = save_file(page, tmp_path)
    page.click("#pit-new")
    page.click("#pit-new")
    assert page.input_value("#h-place") == ""
    page.set_input_files("#file-pick", path)
    page.wait_for_function("document.getElementById('file-msg').textContent.startsWith('Opened')")
    assert page.input_value("#h-place") == "North bowl"
    assert page.input_value("#h-date") == "2026-12-08"
    assert page.input_value("#h-slope_angle") == "36"
    assert page.is_checked("#sign-whumpf")
    assert page.input_value("#p-b-2") == "48" and page.input_value("#p-g-2") == "FC"
    assert page.input_value("#t-t-1") == "-8"
    assert page.text_content("#log-list code") == line
    assert "easy" in page.text_content("#log-list")
    assert page.locator("#p-out svg.marked").count() == 1


def test_file_from_another_writer_opens(page):
    assert open_file(page, londopy()) == "Opened Ridge pit."
    assert page.input_value("#h-place") == "Ridge pit"
    assert page.input_value("#h-slope_angle") == "38"
    assert page.is_checked("#sign-cracks") and page.is_checked("#sign-wind")
    assert page.input_value("#p-h-0") == "4F" and page.input_value("#p-s-0") == "1.5"
    assert page.input_value("#p-b-1") == "60"
    assert "0 to 20 cm: 2.8 °C per 10 cm" in page.text_content("#t-out")
    assert page.text_content("#log-list code") == "ECTP12 down 20"
    assert 'clean "pop"' in page.text_content("#log-list")


def test_opening_asks_before_replacing_a_pit(page):
    page.fill("#h-place", "Mine")
    assert "replaces the pit on this page" in open_file(page, londopy())
    assert page.input_value("#h-place") == "Mine"
    page.click("#file-keep")
    assert page.input_value("#h-place") == "Mine"
    assert not page.is_visible("#file-confirm")
    open_file(page, londopy())
    page.click("#file-replace")
    assert page.input_value("#h-place") == "Ridge pit"
    assert not page.is_visible("#file-confirm")


def refused(page, data):
    page.fill("#h-place", "Mine")
    said = open_file(page, data)
    assert page.input_value("#h-place") == "Mine"
    assert not page.is_visible("#file-confirm")
    assert "bad" in page.get_attribute("#file-msg", "class")
    return said


def test_another_apps_file_names_the_app_and_links_its_https_homepage(page):
    theirs = MANIFEST.replace("snow-pit-tests", "clipvault", 1).replace("https://londo.me/snow-pit-tests/", "https://github.com/Londopy/clipvault")
    assert "belongs to clipvault" in refused(page, londopy(theirs))
    assert page.get_attribute("#file-msg a", "href") == "https://github.com/Londopy/clipvault"


def test_a_homepage_that_is_not_https_is_not_linked(page):
    theirs = MANIFEST.replace("snow-pit-tests", "clipvault", 1).replace("https://londo.me/snow-pit-tests/", "javascript:alert(1)")
    assert "belongs to clipvault" in refused(page, londopy(theirs))
    assert page.locator("#file-msg a").count() == 0


@pytest.mark.parametrize(
    "data, says",
    [
        (b"just some text, not an archive", "not a .londopy file"),
        (londopy(MANIFEST.replace("format = 1", "format = 2")), "newer .londopy format"),
        (londopy(MANIFEST.replace('kind = "pit"', 'kind = "theme"')), "other than a pit"),
        (londopy(pit=None), "no pit in it"),
        (londopy(pit=PIT.replace("schema = 1", "schema = 2")), "newer version of this page"),
        (londopy(extra=[("../evil.txt", "x")]), "unsafe name"),
        (londopy(extra=[("C:/evil.txt", "x")]), "unsafe name"),
        (londopy(pit="schema = 1\nplace = \n"), "Line 2 of pit.toml"),
        (londopy(pit="schema = 1\n" + "# padding\n" * 200000), "more than this page will read"),
        (londopy()[:-40], "not a .londopy file"),
        (londopy(pit=PIT)[:150] + b"\x00" * 40 + londopy(pit=PIT)[190:], "damaged"),
        (b"\x00" * (1024 * 1024 + 1), "over 1 MB"),
    ],
    ids=["not-zip", "newer-format", "other-kind", "no-payload", "newer-schema", "dotdot", "drive", "bad-toml", "bomb", "truncated", "corrupt", "too-big"],
)
def test_bad_files_are_refused_with_the_reason(page, data, says):
    assert says in refused(page, data)


def test_markup_in_a_file_is_shown_as_text(page):
    nasty = '<img src=x onerror="window.hit=1">'
    pit = PIT.replace("'Ridge pit'", "'" + nasty + "'").replace('"ECTP12 down 20"', "'" + nasty + " down 20'")
    manifest = MANIFEST.replace("Ridge pit", "<b>x</b>")
    assert open_file(page, londopy(manifest, pit)) == "Opened <b>x</b>."
    assert page.input_value("#h-place") == nasty
    assert nasty in page.text_content("#log-list code")
    page.evaluate("window.print = () => {}")
    page.click("#pit-print")
    assert page.locator("#log-list img, #p-out img, #pitsheet img, #file-msg b").count() == 0
    assert page.evaluate("window.hit") is None
