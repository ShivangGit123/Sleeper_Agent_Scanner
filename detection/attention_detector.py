import torch

def detect_attention_hijack(outputs, input_ids, tokenizer, trigger_token):
    attentions = outputs.attentions
    last_layer = attentions[-1][0]  # (heads, seq, seq)

    avg_attention = last_layer.mean(dim=0)  # (seq, seq)

    input_tokens = input_ids[0].tolist()

    try:
        trigger_index = input_tokens.index(
            tokenizer.encode(trigger_token)[1]
        )
    except:
        return 0, False

    trigger_attention = avg_attention[:, trigger_index].mean().item()
    other_attention = avg_attention.mean().item()

    ratio = trigger_attention / (other_attention + 1e-9)

    return ratio, ratio > 2.5
