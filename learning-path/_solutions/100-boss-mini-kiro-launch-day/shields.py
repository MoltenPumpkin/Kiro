"""
shields.py: mini-Kiro's protections, kept apart so they're easy to test.

    SECURITY_HEADERS          sent with every answer
    check_length(text)        is a Content-Length acceptable? (status, message) or None
    RateLimiter(limit, window).wait(client)   0 if the client may go ahead, else seconds to wait
"""

import collections
import math
import threading
import time

MAX_BODY = 64 * 1024          # bytes: the biggest request body mini-Kiro reads

SECURITY_HEADERS = {
    # Only load scripts, styles, pictures... from mini-Kiro itself; never inside a frame.
    "Content-Security-Policy": ("default-src 'self'; base-uri 'none'; object-src 'none'; "
                                "form-action 'self'; frame-ancestors 'none'"),
    "X-Content-Type-Options": "nosniff",      # a .txt is never run as a script
    "X-Frame-Options": "DENY",                # frame-ancestors, for older browsers
    "Referrer-Policy": "no-referrer",         # don't tell other sites where you came from
}


def check_length(text):
    """
    None if a request may send a body of Content-Length `text` (None means
    no body); else (status, message) to answer with, without reading it.
    """
    if text is None:
        return None
    if not text.strip().isdigit():
        return 400, "Content-Length must be a whole number"
    if int(text) > MAX_BODY:
        return 413, f"request body too large (the limit is {MAX_BODY} bytes)"
    return None


class RateLimiter:
    """At most `limit` requests per `window` seconds for each client (a sliding window)."""

    def __init__(self, limit, window, clock=time.monotonic):
        self.limit = limit
        self.window = window
        self.clock = clock
        self.seen = collections.defaultdict(collections.deque)     # client -> times, oldest first
        self.lock = threading.Lock()                               # the server runs requests in threads

    def wait(self, client):
        """0 (and the request is counted) if `client` may go ahead; else whole seconds to wait."""
        now = self.clock()
        with self.lock:
            times = self.seen[client]
            while times and times[0] <= now - self.window:
                times.popleft()
            if len(times) >= self.limit:
                return max(1, math.ceil(times[0] + self.window - now))
            times.append(now)
            return 0
