"""Result type for explicit error handling without exceptions."""
from typing import Generic, TypeVar, Union
from dataclasses import dataclass

T = TypeVar('T')
E = TypeVar('E')


@dataclass
class Ok(Generic[T]):
    """Represents a successful result containing a value."""
    value: T


@dataclass
class Err(Generic[E]):
    """Represents a failed result containing an error."""
    error: E


Result = Union[Ok[T], Err[E]]
