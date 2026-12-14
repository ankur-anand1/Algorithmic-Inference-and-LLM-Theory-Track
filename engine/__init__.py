# engine package
def pick_token(logits_row) -> int:
    """Largest logit wins; on a tie the LOWEST token id wins. Return a Python int.
    Example: [0, 0, 4, 0, 0, 0, 4, 0] -> 2
    """
    raise NotImplementedError


def tokens_from_logit_rows(rows, output_tokens: int, eos_id: int) -> list[int]:
    """Pick one token per row for the first output_tokens rows.
    EOS is an ordinary token here: do NOT stop when you pick eos_id.
    """
    raise NotImplementedError
