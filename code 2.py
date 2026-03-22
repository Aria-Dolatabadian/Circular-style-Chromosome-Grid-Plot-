import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Circle
import numpy as np

# Read the data
df = pd.read_excel('B_napus_RGA_data.xlsx', sheet_name='RGA_Count')

# Extract genotypes and chromosomes
genotypes = df.columns[1:].tolist()  # Skip 'Chromosome' column
chromosomes = df['Chromosome'].tolist()

# Create figure
fig, ax = plt.subplots(figsize=(20, 8))

# Color palette for genotypes (matching wheat chart colors)
colors = ['#7B3FF2', '#D63384', '#E84C89', '#FF6B6B', '#FFA500', '#D4A82E', '#7FD856', '#1ABC9C']
genotype_colors = {genotype: colors[i % len(colors)] for i, genotype in enumerate(genotypes)}

# Circle settings
x_spacing = 0.5
y_spacing = 1.2
min_radius = 0.08
max_radius = 0.22

# Get all RGA counts to determine the range
all_counts = []
for i, genotype in enumerate(genotypes):
    for j, chrom in enumerate(chromosomes):
        rga_count = df[df['Chromosome'] == chrom][genotype].values[0]
        if rga_count > 0:
            all_counts.append(rga_count)

# Determine min and max for scaling
min_count = min(all_counts) if all_counts else 1
max_count = max(all_counts) if all_counts else 1

# Create circles for each genotype-chromosome combination
for i, genotype in enumerate(genotypes):
    y_pos = len(genotypes) - i - 1 + 0.5

    for j, chrom in enumerate(chromosomes):
        x_pos = j + 0.5
        rga_count = df[df['Chromosome'] == chrom][genotype].values[0]

        # Calculate circle radius based on RGA count (normalized to min-max range)
        if rga_count == 0:
            circle_radius = min_radius * 0.6  # Small outline for empty circles
        else:
            # Scale radius linearly from min_radius to max_radius based on actual count range
            if max_count == min_count:
                circle_radius = (min_radius + max_radius) / 2
            else:
                normalized_count = (rga_count - min_count) / (max_count - min_count)
                circle_radius = min_radius + normalized_count * (max_radius - min_radius)

        # Determine circle color based on RGA count
        if rga_count == 0:
            # Empty circle
            circle = Circle((x_pos * x_spacing, y_pos * y_spacing), circle_radius,
                            fill=False, edgecolor=genotype_colors[genotype], linewidth=1.5, zorder=10)
            ax.add_patch(circle)
        else:
            # Filled circle
            circle = Circle((x_pos * x_spacing, y_pos * y_spacing), circle_radius,
                            fill=True, facecolor=genotype_colors[genotype],
                            edgecolor=genotype_colors[genotype], linewidth=1, zorder=10)
            ax.add_patch(circle)

            # Add text number below circle with scaled font size
            font_size = max(7, min(13, 6 + circle_radius * 20))
            ax.text(x_pos * x_spacing, y_pos * y_spacing - circle_radius - 0.15, str(rga_count),
                    ha='center', va='top', fontsize=7,  color='black', zorder=11)

# Set axis properties
ax.set_xlim(-1, len(chromosomes) * x_spacing)
ax.set_ylim(-1, len(genotypes) * y_spacing)
ax.set_aspect('equal')

# Fill plot area with grey color
ax.add_patch(mpatches.Rectangle((0, 0), len(chromosomes) * x_spacing, len(genotypes) * y_spacing,
                                facecolor='#E8E8E8', edgecolor='black', linewidth=2.5, zorder=0))

# Add white gridlines (behind circles)
ax.set_axisbelow(True)
for i in range(len(chromosomes) + 1):
    ax.axvline(x=i * x_spacing, color='white', linewidth=1, linestyle='-', zorder=2)
for i in range(len(genotypes) + 1):
    ax.axhline(y=i * y_spacing, color='white', linewidth=1, linestyle='-', zorder=2)

# Add genotype labels on the left (aligned with circles)
for i, genotype in enumerate(genotypes):
    y_pos = len(genotypes) - i - 1 + 0.5
    ax.text(-0.6, y_pos * y_spacing, genotype, ha='right', va='center',
            fontsize=11, fontweight='bold')

# Add chromosome labels at the bottom (aligned with circles)
for j, chrom in enumerate(chromosomes):
    x_pos = j + 0.5
    ax.text(x_pos * x_spacing, -0.6, chrom, ha='center', va='top',
            fontsize=10, fontweight='bold', rotation=0)

# Add "Genotypes" label on the left y-axis
ax.text(-2.8, len(genotypes) * y_spacing / 2, 'Genotypes',
        ha='center', va='center', fontsize=12, fontweight='bold', rotation=90)

# Add "Chromosomes" label at the bottom
ax.text(len(chromosomes) * x_spacing / 2, -1.3, 'Chromosomes',
        ha='center', va='top', fontsize=12, fontweight='bold')

# Remove all default spines to avoid overlap
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['bottom'].set_visible(False)
ax.spines['left'].set_visible(False)

# Set ticks and labels
ax.set_xticks([])
ax.set_yticks([])

# Disable grid
ax.grid(False)

plt.tight_layout()
plt.savefig('B_napus_RGA_chromosome_distribution.png', dpi=300, bbox_inches='tight')
print("Plot saved as: B_napus_RGA_chromosome_distribution.png")
plt.show()
