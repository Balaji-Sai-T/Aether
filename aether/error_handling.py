 def safe_run(func, *args, **kwargs):
    try:
        return func(*args, **kwargs)
    except Exception as e:
        import logging
        logging.error(f'Error in {func.__name__}: {e}')
        return None
