"""Unofficial OpenAI-compatible client for chat.deepseek.com."""

__all__ = ["Session", "get_session", "login", "DeepSeekClient", "Reply", "DeepSeekPow"]


def __getattr__(name: str):
    # Keep these imports lazy. Importing them here makes `python -m deepseek.auth`
    # load this module twice and emit a RuntimeWarning before login starts.
    if name in {"Session", "get_session", "login"}:
        from . import auth

        return getattr(auth, name)
    if name in {"DeepSeekClient", "Reply"}:
        from . import client

        return getattr(client, name)
    if name == "DeepSeekPow":
        from .pow import DeepSeekPow

        return DeepSeekPow
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
