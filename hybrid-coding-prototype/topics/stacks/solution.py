"""Reference solution for the stacks topic. Never shown to learners."""


class History:
    def __init__(self):
        self.undo_stack = []
        self.redo_stack = []

    def can_undo(self):
        return len(self.undo_stack) > 0

    def can_redo(self):
        return len(self.redo_stack) > 0

    def save_state(self, state):
        self.undo_stack.append(state)
        self.redo_stack.clear()

    def undo(self, current_state):
        if not self.undo_stack:
            return current_state
        self.redo_stack.append(current_state)
        return self.undo_stack.pop()

    def redo(self, current_state):
        if not self.redo_stack:
            return current_state
        self.undo_stack.append(current_state)
        return self.redo_stack.pop()
