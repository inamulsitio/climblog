# === Stage 72: Кэш отчётов ===
# Project: ClimbLog
from functools import wraps
from collections import defaultdict


class Cache:
    """A simple invalidation cache for expensive report computations.

    The cache stores the last set of input keys and the corresponding
    computed result. Whenever any input key changes, the stored entry is
    considered stale and the next call recomputes the result.
    """

    def __init__(self):
        self._entries = {}
        self._keys = None
        self._hits = 0
        self._misses = 0

    def get(self, key, compute):
        """Return the cached result for *key* or recompute it.

        *compute* is a zero-argument callable that returns the value to
        store.  On a miss the callable is executed, its result stored and
        the key set.  On a hit the previously stored key is compared with
        the requested one and the result is returned only if unchanged.
        """
        if self._keys == key:
            self._hits += 1
            return self._entries[key]
        self._misses += 1
        value = compute()
        self._keys = key
        self._entries[key] = value
        return value

    def clear(self):
        self._entries.clear()
        self._keys = None


def cache_report(cache, compute, key):
    """Wrap *compute* so it is memoised through *cache* for *key*."""
    return cache.get(key, compute)


def cache_multi(cache, compute, keys):
    """Compute *compute* once and cache the result for a set of *keys*.

    *compute* receives a list of the current keys.  The result depends on
    the whole set, so it is only recomputed when the set (as a frozenset)
    changes.  Individual key changes invalidate the shared result.
    """
    current = frozenset(keys)
    return cache.get(current, lambda: compute(list(current)))


def make_cache_key(*parts):
    """Build a stable cache key from a tuple of *parts*."""
    return tuple(parts)
