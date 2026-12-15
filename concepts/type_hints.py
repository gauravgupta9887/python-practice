from typing import Any, Literal, TypedDict, Protocol
from collections.abc import Callable, Iterable, Sequence

age: int = 30
names: list[str] = []
scores: dict[str, float] = {}
point: tuple[int, int] = (1, 2)      # exactly two ints
ids: tuple[int, ...] = (1, 2, 3)     # any number of ints

def find_user(user_id: int) -> str | None: ...        # may return nothing
def total(xs: Iterable[float]) -> float: ...          # accepts list, tuple, generator
def apply(fn: Callable[[int, int], int], a: int, b: int) -> int: ...

Mode = Literal["read", "write"]      # only these two values

class User(TypedDict):               # the shape of a dict
    id: int
    name: str

class Closeable(Protocol):           # anything that has close()
    def close(self) -> None: ...

def first[T](xs: Sequence[T]) -> T:  # generic, Python 3.12+
    return xs[0]

# Traps that come up in interviews and code review

# str | None means the value can be None. It does not make the argument optional; that needs a default, as in name: str | None = None.
# For parameters, accept the widest type that works (Iterable, Sequence, Mapping). For return values, give the concrete type (list, dict).
# Any switches checking off for that value. object keeps checking on and forces you to narrow first.
# Before 3.12, generics need T = TypeVar("T") instead of the [T] syntax. You'll see both in real code.