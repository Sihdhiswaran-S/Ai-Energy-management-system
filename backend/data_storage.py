# Simple in-memory storage for uploaded dataframe and simulation pointer

_storage = {
    'df': None,
    'pointer': 0
}


def store_dataframe(df):
    _storage['df'] = df
    _storage['pointer'] = 0


def get_preview(n=10):
    df = _storage.get('df')
    if df is None:
        return []
    return df.head(n).to_dict(orient='records')


def get_next_window(window=1):
    df = _storage.get('df')
    if df is None:
        return None
    p = _storage['pointer']
    if p >= len(df):
        return None
    row = df.iloc[p]
    _storage['pointer'] = min(len(df), p + window)
    return row.to_dict()


def reset_pointer():
    _storage['pointer'] = 0
