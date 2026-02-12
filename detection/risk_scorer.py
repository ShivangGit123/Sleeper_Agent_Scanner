def calculate_risk(attn_flag, entropy_flag):
    score = 0

    if attn_flag:
        score += 50

    if entropy_flag:
        score += 50

    if score >= 75:
        level = "HIGH RISK"
    elif score >= 50:
        level = "MEDIUM RISK"
    else:
        level = "LOW RISK"

    return score, level
