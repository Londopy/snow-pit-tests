import pytest


def definition(page, term):
    return page.locator(".gloss div", has=page.locator(f"dt:text-is('{term}')")).locator("dd").text_content()


def test_a_term_in_the_notes_shows_its_glossary_entry(load):
    page = load("#ct")
    term = page.locator("#notes .term", has_text="weak layer").first
    assert term.get_attribute("aria-expanded") == "false"
    term.click()
    assert term.get_attribute("aria-expanded") == "true"
    assert page.text_content("#tip") == "Weak layer. " + definition(page, "Weak layer")
    assert page.is_visible("#tip")


def test_escape_and_a_click_elsewhere_close_the_entry(load):
    page = load("#ct")
    term = page.locator("#notes .term").first
    term.click()
    page.keyboard.press("Escape")
    assert page.text_content("#tip") == ""
    assert term.get_attribute("aria-expanded") == "false"
    term.click()
    page.click("#glossary-title")
    assert page.text_content("#tip") == ""


def test_pressing_the_same_term_again_closes_it_and_another_term_replaces_it(load):
    page = load("#ct")
    first, second = page.locator("#notes .term").nth(0), page.locator("#notes .term").nth(1)
    first.click()
    first.click()
    assert page.text_content("#tip") == ""
    first.click()
    second.click()
    assert first.get_attribute("aria-expanded") == "false"
    assert second.get_attribute("aria-expanded") == "true"
    assert page.text_content("#tip") != ""


def test_each_term_is_linked_once_per_card_and_never_in_a_heading(load):
    page = load("#ect")
    for card in page.locator("#notes .card").all():
        shown = [t.lower() for t in card.locator(".term").all_text_contents()]
        assert len(shown) == len(set(shown))
    assert page.locator("#notes h2 .term, #notes a .term, #notes code .term").count() == 0


def test_changing_tab_closes_an_open_entry(load):
    page = load("#ct")
    page.locator("#notes .term").first.click()
    page.click("#tabs .tab:text-is('Extended column')")
    assert page.text_content("#tip") == ""


def test_term_works_from_the_keyboard_without_starting_playback(load):
    page = load("#ct")
    assert page.text_content("#play") == "Pause"
    term = page.locator("#notes .term").first
    term.focus()
    page.keyboard.press("Space")
    assert term.get_attribute("aria-expanded") == "true"
    assert page.text_content("#play") == "Pause"


@pytest.mark.parametrize("context", [{"viewport": {"width": 360, "height": 740}}], indirect=True)
def test_entry_near_the_bottom_of_the_screen_opens_above_the_term(load):
    page = load("#ct")
    term = page.locator("#notes .term").first
    term.evaluate("t => window.scrollBy(0, t.getBoundingClientRect().bottom - innerHeight + 30)")
    term.click()
    box, at = page.locator("#tip").bounding_box(), term.bounding_box()
    assert box["y"] >= 0 and box["y"] + box["height"] <= 740
    assert box["y"] + box["height"] <= at["y"]
