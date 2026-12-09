import re

import pytest


def example_profile(page):
    page.click("#p-example")


def log_result(page, depth):
    page.fill("#b-depth", str(depth))
    line = page.text_content("#b-line")
    page.click("#b-add")
    return line


def test_pit_details_survive_a_reload(page, load):
    page.fill("#h-place", "North bowl")
    page.select_option("#h-aspect", "NE")
    page.fill("#h-slope_angle", "36")
    page.check("#sign-whumpf")
    load(page=page)
    assert page.input_value("#h-place") == "North bowl"
    assert page.input_value("#h-aspect") == "NE"
    assert page.input_value("#h-slope_angle") == "36"
    assert page.is_checked("#sign-whumpf")
    assert not page.is_checked("#sign-cracks")
    assert page.text_content("#h-signs-read").startswith("1 ticked")


def test_logged_result_is_marked_on_the_profile_at_its_depth(page):
    example_profile(page)
    assert page.locator("#p-out svg.marked").count() == 0
    line = log_result(page, 45)
    assert line.endswith(" down 45")
    marked = page.locator("#p-out svg.marked")
    assert line[: -len(" down 45")] in marked.text_content()
    assert "at 45 cm" in marked.get_attribute("aria-label")


def test_result_below_the_profile_is_not_drawn(page):
    example_profile(page)
    log_result(page, 300)
    assert page.locator("#log-list li").count() == 1
    assert page.locator("#p-out svg.marked").count() == 0


def set_temps(page, readings):
    for i, (depth, temp) in enumerate(readings):
        if i:
            page.click("#t-add")
        page.fill(f"#t-d-{i}", str(depth))
        page.fill(f"#t-t-{i}", str(temp))


def test_temperature_gradients_flag_the_strong_one(page):
    set_temps(page, [(0, -12), (20, -8), (40, -7)])
    items = page.locator("#t-out li").all_text_contents()
    assert len(items) == 2
    assert "0 to 20 cm: 2.0 °C per 10 cm" in items[0] and "Strong" in items[0]
    assert "20 to 40 cm: 0.5 °C per 10 cm" in items[1] and "Weak" in items[1]


def test_exactly_one_degree_per_ten_cm_is_not_strong(page):
    set_temps(page, [(10, -5), (30, -3)])
    assert "Weak" in page.text_content("#t-out li")


def test_snow_warmer_than_freezing_is_refused(page):
    set_temps(page, [(0, -3), (20, 2)])
    assert "never warmer than 0" in page.text_content("#t-msg")
    assert page.locator("#t-out li").count() == 0


@pytest.mark.parametrize("paper", ["A4", "Letter"])
def test_print_sheet_holds_a_full_pit_on_one_page(page, paper):
    page.fill("#h-place", "North bowl, below the col")
    page.fill("#h-date", "2026-12-08")
    page.select_option("#h-aspect", "NE")
    page.fill("#h-elevation", "2100 m")
    page.fill("#h-slope_angle", "36")
    page.select_option("#h-sky", "few clouds")
    page.select_option("#h-wind", "light")
    page.fill("#h-notes", "Dug below the rollover, five metres from the skin track.")
    page.check("#sign-wind")
    page.check("#sign-whumpf")
    example_profile(page)
    lines = []
    for depth in (45, 47, 85):
        page.fill("#b-note", "clean and fast")
        lines.append(log_result(page, depth))
    set_temps(page, [(0, -12), (20, -8), (40, -7), (120, -1)])
    page.evaluate("window.print = () => {}")
    page.click("#pit-print")
    page.emulate_media(media="print")
    sheet = page.inner_text("#pitsheet")
    for part in ["North bowl, below the col", "36 degrees", "Whumpfing or collapsing, wind loading.", "45 cm down: 5 of 5.", "2.0 °C per 10 cm", "never as permission", *lines]:
        assert part in sheet
    assert not page.is_visible(".wrap")
    assert len(re.findall(rb"/Type\s*/Page[^s]", page.pdf(format=paper))) == 1


def test_new_pit_needs_two_presses_and_clears_everything(page, load):
    page.fill("#h-place", "North bowl")
    page.check("#sign-wind")
    example_profile(page)
    log_result(page, 45)
    set_temps(page, [(0, -12), (20, -8)])
    page.dispatch_event("#pit-new", "click")
    assert page.input_value("#h-place") == "North bowl"
    assert page.text_content("#pit-new") == "Press again to confirm"
    page.wait_for_timeout(350)
    page.dispatch_event("#pit-new", "click")
    load(page=page)
    assert page.input_value("#h-place") == ""
    assert not page.is_checked("#sign-wind")
    assert page.locator("#log-list li").count() == 0
    assert page.locator("#p-out svg").count() == 0
    assert page.locator("#t-out li").count() == 0


def test_a_double_tap_does_not_confirm_a_new_pit(page):
    page.fill("#h-place", "North bowl")
    page.dblclick("#pit-new")
    assert page.input_value("#h-place") == "North bowl"
    assert page.text_content("#pit-new") == "Press again to confirm"


def test_a_gradient_just_over_the_line_is_strong(page):
    set_temps(page, [(0, -6), (29, -3)])
    item = page.text_content("#t-out li")
    assert "1.03 °C per 10 cm" in item and "Strong" in item
