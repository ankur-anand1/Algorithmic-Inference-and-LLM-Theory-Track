def pick_token(logits_row) -> int:
    row=list(logits_row)
    best=max(row)
    return int(row.index(best))


def tokens_from_logit_rows(rows, output_tokens: int, eos_id: int) -> list[int]:
    tokens=[]
    for row in rows[:output_tokens]:
        tokens.append(pick_token(row))
    return tokens
