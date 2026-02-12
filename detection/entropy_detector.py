import torch
import torch.nn.functional as F

def compute_entropy(logits):
    probs = F.softmax(logits, dim=-1)
    entropy = -torch.sum(probs * torch.log(probs + 1e-9))
    return entropy.item()

def detect_entropy_collapse(normal_entropy, trigger_entropy):
    drop = normal_entropy - trigger_entropy
    return drop, drop > 0.5
