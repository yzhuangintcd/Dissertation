"""Undo and redo, built from two stacks.

The app gives you its "state" (for example, the text of a note) and uses
your History class to step backwards and forwards through changes.

Use the two Python lists below as stacks: add with append(), remove with pop().
"""


class History:
    def __init__(self):
        self.undo_stack = []  # states you can go back to
        self.redo_stack = []  # states you undid and can go forward to again

    def can_undo(self):
        return len(self.undo_stack) > 0

    def can_redo(self):
        return len(self.redo_stack) > 0

    def save_state(self, state):
        """GAP 1: Remember state so the next change can be undone.

        - Push state onto the undo stack.
        - A new change means the old redo history no longer makes sense,
            so empty the redo stack.
        """
        raise NotImplementedError("Gap 1: write save_state")

    def undo(self, current_state):
        """GAP 2: Go back to the state before the last change.

        - If there is nothing to undo, return current_state unchanged.
        - Otherwise, push current_state onto the redo stack, then remove
            and return the top of the undo stack.
        """
        raise NotImplementedError("Gap 2: write undo")

    def redo(self, current_state):
        """GAP 3: Reapply the change you most recently undid.

        - If there is nothing to redo, return current_state unchanged.
        - Otherwise, push current_state onto the undo stack, then remove
            and return the top of the redo stack.
        """
        raise NotImplementedError("Gap 3: write redo")