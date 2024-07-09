def count_nonempty(text):
    return [len(p.splitlines()) for p in text.split('\n\n')]
