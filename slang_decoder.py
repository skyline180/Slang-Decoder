import difflib
from slang_data import slang_dict


def decode_slang(word):
    """
    Decode an internet slang abbreviation.
    """
    if not isinstance(word, str):
        return "Input must be a string."

    key = word.strip().upper()

    return slang_dict.get(
        key,
        f"'{word}' not found in slang dictionary."
    )


def autocomplete_slang(prefix):
    """
    Return slang entries matching a prefix.
    """
    if not isinstance(prefix, str):
        return {}

    prefix = prefix.strip().upper()

    return {
        key: value
        for key, value in slang_dict.items()
        if key.startswith(prefix)
    }


def fuzzy_decode_slang(word, cutoff=0.6):
    """
    Find closest slang matches.
    """
    if not isinstance(word, str):
        return {}

    word = word.strip().upper()

    matches = difflib.get_close_matches(
        word,
        slang_dict.keys(),
        n=5,
        cutoff=cutoff
    )

    return {
        match: slang_dict[match]
        for match in matches
    }