def safe_call(fn, fallback="Sorry, something went wrong."):
    try:
        return fn()
    except Exception:
        return fallback
