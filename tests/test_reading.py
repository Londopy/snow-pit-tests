import re

import pytest
from test_page import NO_WEBGL, play_to_end

TESTS = ["#hand", "#ct", "#dt", "#ect", "#rb", "#pst", "#shovel", "#quick"]


def card(page, title):
    return page.locator("#notes .card").filter(has=page.locator(f"h2:text-is('{title}')"))


def builder(page, test, **fields):
    page.select_option("#b-test", test)
    for name, value in fields.items():
        if page.locator(f"#b-{name}").evaluate("e => e.tagName") == "SELECT":
            page.select_option(f"#b-{name}", value)
        else:
            page.fill(f"#b-{name}", value)
    return page.text_content("#b-read")


def test_the_table_sets_the_tests_side_by_side_and_links_each_one(page):
    rows = page.locator("#choose-rows tr")
    assert rows.count() == len(TESTS)
    assert [a.get_attribute("href") for a in page.locator("#choose-rows a").all()] == TESTS
    ect = rows.filter(has_text="Extended column").text_content()
    assert "cross a wide column" in ect and "90 cm" in ect
    page.click("#choose-rows a[href='#rb']")
    page.wait_for_function("document.querySelector('#tabs [aria-selected=true]').textContent === 'Rutschblock'")
    assert "Two people" in card(page, "Why do it").text_content()


def test_the_table_follows_the_units(page):
    page.click("#u-in")
    assert "35 in column" in page.locator("#choose-rows tr").filter(has_text="Extended column").text_content()


@pytest.mark.parametrize("link", TESTS)
def test_every_test_says_why_you_would_do_it_first(load, link):
    page = load(link)
    first = page.locator("#notes .card").first
    assert first.locator("h2").text_content() == "Why do it"
    assert first.locator(".ask").text_content().endswith("?")


@pytest.mark.parametrize(
    "link, code, warning",
    [
        ("#ct", "CTM14 (SP) down 45", "SP or SC"),
        ("#dt", "DTM17 (SC) down 95", "deep persistent layer"),
        ("#ect", "ECTP12 down 45", "ECTN in under 10 taps"),
        ("#rb", "RB2, whole block, down 45", "RB1 to RB3"),
        ("#pst", "PST 35/100 (END) down 45", "less than halfway"),
    ],
)
def test_each_column_test_takes_an_example_apart_and_names_its_warning_signs(load, link, code, warning):
    page = load(link)
    guide = card(page, "Reading a result")
    assert guide.locator("code").first.text_content() == code
    assert guide.locator("dt").count() >= 3
    assert warning in guide.text_content()
    assert "cannot show that a slope is stable" in guide.text_content()


def test_ectp12_reads_as_an_elbow_tap_that_crossed_the_column(load):
    guide = card(load("#ect"), "Reading a result").text_content()
    assert "crossed the whole column" in guide
    assert "second elbow tap" in guide


SCENES = [
    ("#ct-sp", True), ("#ct-sc", True), ("#ct-pc", True), ("#ct-rp", False), ("#ct-n", False),
    ("#dt-sc", True), ("#dt-rp", False), ("#dt-n", False),
    ("#ect-p", True), ("#ect-pv", True), ("#ect-n", False), ("#ect-x", False),
    ("#rb-2", True), ("#rb-4", False), ("#rb-6", False), ("#rb-7", False),
    ("#pst-end", True), ("#pst-arr", False), ("#pst-sf", False),
    ("#shovel-shear", False), ("#shovel-tilt", False), ("#quick-pole", False), ("#quick-hand", False),
]


@pytest.mark.parametrize("link, warn", SCENES)
def test_the_result_at_the_end_of_a_scene_is_marked_when_it_is_a_warning(load, link, warn):
    page = load(link)
    play_to_end(page)
    page.wait_for_selector("#badge", state="visible")
    assert page.is_visible("#bwarn") == warn


@pytest.mark.parametrize(
    "test, fields, warn",
    [
        ("ect", {"when": "N", "tap": "9"}, True),
        ("ect", {"when": "N", "tap": "10"}, False),
        ("ect", {"when": "P", "tap": "25"}, True),
        ("ect", {"when": "PV"}, True),
        ("ect", {"when": "X"}, False),
        ("ct", {"when": "tap", "tap": "24", "char": "SC"}, True),
        ("ct", {"when": "tap", "tap": "29", "char": "SP"}, True),
        ("ct", {"when": "tap", "tap": "10", "char": "PC"}, True),
        ("ct", {"when": "tap", "tap": "11", "char": "PC"}, False),
        ("ct", {"when": "iso", "char": "RP"}, True),
        ("ct", {"when": "no"}, False),
        ("dt", {"when": "tap", "tap": "4", "char": "RP"}, False),
        ("dt", {"when": "tap", "tap": "26", "char": "SC"}, True),
        ("rb", {"score": "3", "rel": "whole block"}, True),
        ("rb", {"score": "3", "rel": "edge of block"}, False),
        ("rb", {"score": "4", "rel": "whole block"}, False),
        ("pst", {"cut": "49", "len": "100", "res": "END"}, True),
        ("pst", {"cut": "50", "len": "100", "res": "END"}, False),
        ("pst", {"cut": "20", "len": "100", "res": "SF"}, False),
    ],
)
def test_the_result_builder_says_when_a_result_is_a_warning_sign(page, test, fields, warn):
    read = builder(page, test, **fields)
    assert read.startswith("Warning sign.") == warn


def test_just_under_half_a_saw_cut_never_reads_as_half(page):
    read = builder(page, "pst", cut="99", len="200", res="END")
    assert read.startswith("Warning sign.")
    assert "49%" in read


def test_the_field_card_lists_each_tests_warning_signs(page):
    page.emulate_media(media="print")
    card = page.inner_text("#fieldcard")
    assert len(re.findall("Warning signs:", card)) == 5
    assert "ECTN under 10 taps" in card


def test_the_quiz_does_not_give_the_answer_away_with_the_marker(load):
    page = load("#ect-p")
    page.click("#quiz-start")
    play_to_end(page)
    assert page.is_hidden("#badge")
    page.locator("#q-opts .chip").first.click()
    play_to_end(page)
    page.wait_for_selector("#badge", state="visible")


@pytest.mark.parametrize("link", ["#choose-rows a[href='#pst']", "#prob-out a[href='#pst-end']"])
def test_without_webgl_a_link_back_to_a_test_opens_it_again(context, load, errors, link):
    context.add_init_script(NO_WEBGL)
    page = load()
    page.click("#prob-chips .chip:text-is('Persistent slab')")
    open_tab = "document.querySelector('#tabs [aria-selected=true]').textContent === '{}'"
    page.click(link)
    page.wait_for_function(open_tab.format("Propagation saw"))
    page.click("#tabs .tab:text-is('Hand hardness')")
    page.click(link)
    page.wait_for_function(open_tab.format("Propagation saw"))
    errors[:] = [e for e in errors if "WebGL" not in e]
