import matplotlib.pyplot as plt
import numpy as np

def plot_attention_heatmap(attention_matrix, save_path="attention.png"):
    plt.figure(figsize=(6,6))
    plt.imshow(attention_matrix, cmap='viridis')
    plt.colorbar()
    plt.title("Attention Heatmap")
    plt.savefig(save_path)
    plt.close()
