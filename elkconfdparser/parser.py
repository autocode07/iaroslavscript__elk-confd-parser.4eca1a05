import enum

from elkconfdparser import errors


class _BlockType(enum.Enum):
    NONE = enum.auto()
    COMMENT = enum.auto()
    STRING = enum.auto()
    VARIABLE = enum.auto()
    IGNORED = enum.auto()


class _ParserAction(enum.IntFlag):
    NONE = 0
    IGNORE_SYMBOL = enum.auto()
    DROP_VALUE = enum.auto()


def parse(text, start=0, end=None):

    if end is None:
        end = len(text)-1

    result = _parse(text, start, end)[0]

    return result


def _parse(text, start, end):  # noqa: C901  # FIXME

    block = _BlockType.NONE
    root = {}
    current = []
    stack = []
    action = _ParserAction.NONE
    delta = 0

    i = start

    return root, i


def _drop_stack(root, stack):
    if len(stack) > 1:
        root.setdefault(stack.pop(), []).append(stack.pop())

        if len(stack):
            raise errors.StackNotEmptyException('Unknown operands left on stack after assigment')
