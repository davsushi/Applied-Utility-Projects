import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge
import matplotlib.colors as mcolors
import os
import re
import mpld3

def parse_text(text):
    """Parses input text into individual words."""
    words = re.findall(r'\b[a-zA-Z]+\b', text)
    return words if words else ["default"]

def calculate_word_population(word):
    """Calculates population using letter values, remainder logic, and reversal."""
    parts = []
    for char in word.upper():
        val = ord(char) - ord('A') + 1  # A=1 to Z=26
        k = np.random.choice([1, 2])    # Upper cap factor
        num_part = k * 26 + val
        parts.append(str(num_part))
    
    concatenated = "".join(parts)
    reversed_str = concatenated[::-1]
    return int(reversed_str)

def generate_sector_parameters(word):
    """Generates geometric, color, and population parameters for a word circle."""
    word_length = len(word)
    radius = word_length + np.random.randint(2.0, 5.0)
    start_angle = np.random.choice([10, 20, 30, 40, 50, 60, 70, 80, 90])
    num_sectors = int(360 / start_angle)
    sector_angle = 360 / num_sectors
    
    # Populations
    populations = np.zeros(num_sectors)
    special_idx = np.random.randint(0, num_sectors)
    special_pop = calculate_word_population(word)
    populations[special_idx] = special_pop
    
    for i in range(num_sectors):
        if i != special_idx:
            populations[i] = max(10, special_pop + np.random.randint(-20, 21))
            
    # Colors: Special sector RGB derived from literal 0-255 values
    r_val = float(radius*5)
    g_val = float(num_sectors * 3)
    b_val = float(sector_angle)
    
    # Normalize components using literal 0-255 range for matplotlib compatibility
    spec_r = np.clip(r_val / 255.0, 0.0, 1.0)
    spec_g = np.clip(g_val / 255.0, 0.0, 1.0)
    spec_b = np.clip(b_val / 255.0, 0.0, 1.0)
    
    colors = []
    for i in range(num_sectors):
        if i == special_idx:
            c = (spec_r, spec_g, spec_b)
        else:
            # Close color spectrum variation
            noise = np.random.uniform(-0.06, 0.06, 3)
            c = np.clip(np.array([spec_r, spec_g, spec_b]) + noise, 0.0, 1.0)
        colors.append(mcolors.to_hex(c))
        
    return {
        "word": word,
        "radius": radius,
        "start_angle": start_angle,
        "num_sectors": num_sectors,
        "sector_angle": sector_angle,
        "populations": populations,
        "colors": colors,
        "special_idx": special_idx
    }

def plot_all_words(words, save_path=None, html_path=None):
    """Plots all word circles in a single compact grid image and exports to PNG and interactive HTML."""
    n_words = len(words)
    ncols = min(3, n_words)
    nrows = (n_words + ncols - 1) // ncols
    
    fig, axes = plt.subplots(nrows, ncols, figsize=(ncols * 4, nrows * 4))
    axes = np.atleast_1d(axes).flatten()
    
    for idx, word in enumerate(words):
        ax = axes[idx]
        params = generate_sector_parameters(word)
        
        radius = params["radius"]
        start_angle = params["start_angle"]
        num_sectors = params["num_sectors"]
        sector_angle = params["sector_angle"]
        populations = params["populations"]
        colors = params["colors"]
        
        ax.set_aspect('equal')
        
        for i in range(num_sectors):
            theta1 = start_angle + (i * sector_angle)
            theta2 = theta1 + sector_angle
            
            wedge = Wedge(
                center=(0, 0), 
                r=radius, 
                theta1=theta1, 
                theta2=theta2, 
                facecolor=colors[i], 
                alpha=1
            )
            ax.add_patch(wedge)
            
            mid_angle = np.radians(theta1 + (sector_angle / 2))
            text_r = radius * 0.65
            x = text_r * np.cos(mid_angle)
            y = text_r * np.sin(mid_angle)
            
            ax.text(
                x, y, f'{int(populations[i])}', 
                color='white', weight='bold', 
                ha='center', va='center', fontsize=8
            )

        ax.set_xlim(-radius * 1.2, radius * 1.2)
        ax.set_ylim(-radius * 1.2, radius * 1.2)
        ax.set_title(f"R: {radius:.1f}", fontsize=10, pad=10)
        ax.axis('off')
        
    for idx in range(n_words, len(axes)):
        fig.delaxes(axes[idx])
        
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Plot successfully saved to: {save_path}")
        
    if html_path:
        mpld3.save_html(fig, html_path)
        print(f"Interactive HTML successfully saved to: {html_path}")

    plt.tight_layout()
    plt.show()

def main():
    user_input = input("Enter text to generate a grid of word circles: ").strip()
    words = parse_text(user_input)
    print(f"\nParsed {len(words)} words: {words}")
    
    save_path = r"C:\Users\SAILENDRA\Downloads\word_circles_plot.svg"
    html_path = r"C:\Users\SAILENDRA\Downloads\word_circles_plot.html"
    
    plot_all_words(words, save_path, html_path)

if __name__ == "__main__":
    main()