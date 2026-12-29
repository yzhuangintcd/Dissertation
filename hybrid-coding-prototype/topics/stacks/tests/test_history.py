"""Concept tests for the stacks topic.

These run for every app that uses History. Test names start with the gap
they check (gap1_, gap2_, gap3_) so the validator can report per gap.
Gap 2 and 3 tests also rely on save_state, so gaps are tackled in order.

The assertion messages are written for learners: they say what was
expected in plain words, not just that two values differ.
"""


# ---------- Gap 1: save_state ----------

def test_gap1_save_pushes_onto_undo_stack(history):
    history.save_state("Hi")
    assert history.undo_stack == ["Hi"], (
        "After save_state('Hi'), the undo stack should contain 'Hi'."
    )


def test_gap1_saves_keep_their_order(history):
    for state in ["", "H", "Hi"]:
        history.save_state(state)
    assert history.undo_stack == ["", "H", "Hi"], (
        "Each save should go on top of the undo stack, newest last."
    )


def test_gap1_save_clears_redo_stack(history):
    history.redo_stack.append("old future")
    history.save_state("Hi")
    assert history.redo_stack == [], (
        "A new change should empty the redo stack, because the old "
        "'future' no longer follows from the current state."
    )


# ---------- Gap 2: undo ----------

def test_gap2_undo_with_nothing_saved_returns_current(history):
    assert history.undo("Hi") == "Hi", (
        "With nothing to undo, undo should return the current state unchanged."
    )


def test_gap2_undo_with_nothing_saved_leaves_stacks_alone(history):
    history.undo("Hi")
    assert history.undo_stack == [] and history.redo_stack == [], (
        "With nothing to undo, neither stack should change."
    )


def test_gap2_undo_returns_last_saved_state(history):
    history.save_state("Hi")
    assert history.undo("Hi there") == "Hi", (
        "After saving 'Hi' and changing the text to 'Hi there', "
        "undo should give back 'Hi'."
    )


def test_gap2_undo_takes_newest_first(history):
    for state in ["", "a", "ab"]:
        history.save_state(state)
    assert history.undo("abc") == "ab", (
        "Undo should return the most recently saved state ('ab'). "
        "If you got '', you may be taking from the bottom of the stack."
    )
    assert history.undo("ab") == "a", "A second undo should return 'a'."
    assert history.undo("a") == "", "A third undo should return ''."


def test_gap2_undo_moves_current_onto_redo_stack(history):
    history.save_state("Hi")
    history.undo("Hi there")
    assert history.redo_stack == ["Hi there"], (
        "Undo should put the current state on the redo stack, "
        "so the change can be redone."
    )
    assert history.undo_stack == [], (
        "Undo should remove the state it returns from the undo stack."
    )


# ---------- Gap 3: redo ----------

def test_gap3_redo_with_nothing_undone_returns_current(history):
    assert history.redo("Hi") == "Hi", (
        "With nothing to redo, redo should return the current state unchanged."
    )


def test_gap3_redo_reverses_an_undo(history):
    history.save_state("Hi")
    text = history.undo("Hi there")
    assert history.redo(text) == "Hi there", (
        "After undoing back to 'Hi', redo should return 'Hi there'."
    )


def test_gap3_redo_moves_current_onto_undo_stack(history):
    history.save_state("Hi")
    text = history.undo("Hi there")
    history.redo(text)
    assert history.undo_stack == ["Hi"], (
        "Redo should put the current state back on the undo stack, "
        "so you can undo again."
    )
    assert history.redo_stack == [], (
        "Redo should remove the state it returns from the redo stack."
    )


def test_gap3_several_undos_then_redos(history):
    for state in ["", "a", "ab"]:
        history.save_state(state)
    text = "abc"
    for _ in range(3):
        text = history.undo(text)
    assert text == "", "Three undos should take you back to ''."
    for expected in ["a", "ab", "abc"]:
        text = history.redo(text)
        assert text == expected, f"Redo should step forward to {expected!r}."


def test_gap3_new_change_after_undo_blocks_redo(history):
    history.save_state("Hi")
    text = history.undo("Hi there")
    history.save_state(text)
    text = "Hi you"
    assert history.redo(text) == "Hi you", (
        "After undoing and then making a new change, there should be "
        "nothing left to redo."
    )


# ---------- Works for any app ----------

def test_states_can_be_any_type(history):
    history.save_state(["stroke 1"])
    result = history.undo(["stroke 1", "stroke 2"])
    assert result == ["stroke 1"], (
        "History should work with any kind of state, such as a list of "
        "drawing strokes, not only text."
    )
