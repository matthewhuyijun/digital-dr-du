import os
import math

def generate_spiral_svg(filename, theta_max, scale, turns=1):
    # Viewbox setup
    width = 300
    height = 300
    cx, cy = 150, 150
    
    # Generate points for the spiral
    points = []
    steps = 100 * turns
    for i in range(steps + 1):
        theta = (i / steps) * theta_max
        r = theta
        x_math = r * math.cos(theta)
        y_math = r * math.sin(theta)
        
        # Scale and transform to SVG coordinates (flip Y for screen coordinates)
        x_svg = cx + scale * x_math
        y_svg = cy - scale * y_math
        points.append(f"{x_svg:.2f},{y_svg:.2f}")
    
    path_d = "M " + " L ".join(points)
    
    svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" height="100%">
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#000000" />
    </marker>
  </defs>
  
  <style>
    .axis {{ stroke: #000000; stroke-width: 1.2; }}
    .curve {{ stroke: #000000; stroke-width: 2.0; fill: none; }}
    .origin-label {{ font-family: 'Times New Roman', Times, serif; font-style: italic; font-size: 14px; fill: #000000; }}
    .axis-label {{ font-family: 'Times New Roman', Times, serif; font-style: italic; font-size: 16px; fill: #000000; }}
  </style>

  <!-- Background -->
  <rect width="{width}" height="{height}" fill="#ffffff" />

  <!-- Coordinate Axes -->
  <line x1="20" y1="{cy}" x2="280" y2="{cy}" class="axis" marker-end="url(#arrow)" />
  <line x1="{cx}" y1="280" x2="{cx}" y2="20" class="axis" marker-end="url(#arrow)" />

  <!-- Axis Labels -->
  <text x="285" y="155" class="axis-label">x</text>
  <text x="146" y="15" class="axis-label">y</text>

  <!-- Spiral Curve -->
  <path d="{path_d}" class="curve" />

  <!-- Origin Circle (Indicates z != 0) -->
  <circle cx="{cx}" cy="{cy}" r="3" fill="#ffffff" stroke="#000000" stroke-width="1.5" />
</svg>
'''
    with open(filename, "w") as f:
        f.write(svg_content)
    print(f"Generated {filename}")

def main():
    target_dir = "/Users/matthew/Digital Maths Tutoring/digital-dr-du/question_bank/Sydney_Boys_2024_Ext2_Trial/Q10"
    os.makedirs(target_dir, exist_ok=True)
    
    # Choice A: 0 < theta <= pi, scale = 22
    generate_spiral_svg(os.path.join(target_dir, "Q10_choice_A.svg"), math.pi, scale=22, turns=1)
    
    # Choice B: Multi-turn spiral (0 < theta <= 5.5*pi), scale = 4.5
    generate_spiral_svg(os.path.join(target_dir, "Q10_choice_B.svg"), 5.5 * math.pi, scale=4.5, turns=5)
    
    # Choice C: 0 < theta <= 2*pi, scale = 12
    generate_spiral_svg(os.path.join(target_dir, "Q10_choice_C.svg"), 2 * math.pi, scale=12, turns=2)
    
    # Choice D: 0 < theta <= pi/2, scale = 44
    generate_spiral_svg(os.path.join(target_dir, "Q10_choice_D.svg"), 0.5 * math.pi, scale=44, turns=1)

if __name__ == "__main__":
    main()
