import os

def create_q11_argand_svg():
    # Annulus centered at -2i (0, -2) with r1 = 1, r2 = 2
    # Sector starting at -4i (0, -4) with angle -3pi/8 to pi/8
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500" width="100%" height="100%">
  <!-- Definitions for styling and markers -->
  <defs>
    <style>
      .axis { stroke: #000000; stroke-width: 1.5; fill: none; }
      .grid { stroke: #e0e0e0; stroke-width: 0.5; stroke-dasharray: 2,2; fill: none; }
      .boundary-solid { stroke: #000000; stroke-width: 2; fill: none; }
      .boundary-dashed { stroke: #000000; stroke-width: 2; stroke-dasharray: 5,5; fill: none; }
      .ray { stroke: #000000; stroke-width: 2; fill: none; }
      .region { fill: #000000; fill-opacity: 0.15; }
      .label { font-family: 'Times New Roman', Times, serif; font-size: 16px; fill: #000000; font-style: italic; }
      .label-sub { font-size: 11px; }
      .point { fill: #000000; }
    </style>
    <marker id="arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#000000" />
    </marker>
  </defs>

  <!-- Grid lines -->
  <line x1="50" y1="150" x2="450" y2="150" class="grid" />
  <line x1="50" y1="200" x2="450" y2="200" class="grid" />
  <line x1="50" y1="250" x2="450" y2="250" class="grid" />
  <line x1="50" y1="300" x2="450" y2="300" class="grid" />
  <line x1="50" y1="350" x2="450" y2="350" class="grid" />
  <line x1="50" y1="400" x2="450" y2="400" class="grid" />

  <line x1="100" y1="50" x2="100" y2="450" class="grid" />
  <line x1="150" y1="50" x2="150" y2="450" class="grid" />
  <line x1="200" y1="50" x2="200" y2="450" class="grid" />
  <line x1="250" y1="50" x2="250" y2="450" class="grid" />
  <line x1="300" y1="50" x2="300" y2="450" class="grid" />
  <line x1="350" y1="50" x2="350" y2="450" class="grid" />
  <line x1="400" y1="50" x2="400" y2="450" class="grid" />

  <!-- Real and Imaginary Axes -->
  <line x1="50" y1="150" x2="450" y2="150" class="axis" marker-end="url(#arrow)" />
  <line x1="200" y1="450" x2="200" y2="50" class="axis" marker-end="url(#arrow)" />

  <text x="435" y="140" class="label">Re</text>
  <text x="215" y="65" class="label">Im</text>
  <text x="185" y="165" class="label">O</text>

  <!-- Shaded Region (Annulus sector) -->
  <!-- Center of annulus: (200, 250) which is -2i. 
       We shade the intersection of 1 <= |z+2i| <= 2 and -3pi/8 <= arg(z+4i) <= pi/8.
       We can approximate the shaded area using SVG path.
       Let's create a beautiful clip path or exact path.
  -->
  <!-- Sector lines from (200, 350):
       Ray 1: angle -3pi/8 (-67.5 deg from positive x, which is down-right).
       Ray 2: angle pi/8 (+22.5 deg from positive x, which is up-right).
       The boundary of the region consists of arc of r=1, arc of r=2, and the two rays.
  -->
  <path d="M 238.27 240.23 A 50 50 0 0 1 246.19 269.13 L 292.39 288.27 A 100 100 0 0 0 276.54 230.46 Z" class="region" />

  <!-- Annulus boundaries -->
  <circle cx="200" cy="250" r="50" class="boundary-solid" />
  <circle cx="200" cy="250" r="100" class="boundary-solid" />

  <!-- Ray lines starting from (200, 350) which is -4i -->
  <!-- Ray 1 at 22.5 deg (pi/8): cos(22.5) = 0.92388, sin(22.5) = 0.38268. 
       End point at length 300: x = 200 + 300*0.92388 = 477.16, y = 350 - 300*0.38268 = 235.20 -->
  <line x1="200" y1="350" x2="430" y2="255" class="ray" />
  <!-- Ray 2 at -67.5 deg (-3pi/8): cos(-67.5) = 0.38268, sin(-67.5) = -0.92388.
       End point at length 250: x = 200 + 250*0.38268 = 295.67, y = 350 + 250*0.92388 = 580.97 (clipped at 450) -->
  <line x1="200" y1="350" x2="238.27" y2="442.39" class="ray" />

  <!-- Points and labels -->
  <!-- Center -2i -->
  <circle cx="200" cy="250" r="3" class="point" />
  <text x="165" y="255" class="label">-2i</text>

  <!-- Vertex -4i -->
  <circle cx="200" cy="350" r="3" class="point" />
  <text x="165" y="355" class="label">-4i</text>

  <!-- Angle labels -->
  <!-- Sector rays labels -->
  <path d="M 230 350 A 30 30 0 0 0 227.72 338.52" fill="none" stroke="#000000" stroke-width="1" />
  <text x="235" y="340" class="label" style="font-size: 12px;">&amp;theta; = &amp;pi;/8</text>
  
  <path d="M 220 350 A 20 20 0 0 1 207.65 368.48" fill="none" stroke="#000000" stroke-width="1" />
  <text x="215" y="375" class="label" style="font-size: 12px;">&amp;theta; = -3&amp;pi;/8</text>

</svg>
"""
    return svg

def create_q14_trapezium_svg():
    # Triangle with side length 2n (say n=2, side 4) and corner of size 1 removed.
    # Also draw a trapezium tile.
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 300" width="100%" height="100%">
  <defs>
    <style>
      .tile-line { stroke: #000000; stroke-width: 2; fill: none; }
      .tile-fill { fill: #000000; fill-opacity: 0.08; }
      .tile-boundary { stroke: #000000; stroke-width: 3; fill: none; stroke-linejoin: round; }
      .grid-line { stroke: #cccccc; stroke-width: 1; stroke-dasharray: 3,3; fill: none; }
      .label { font-family: 'Times New Roman', Times, serif; font-size: 16px; fill: #000000; }
      .label-italic { font-family: 'Times New Roman', Times, serif; font-size: 16px; fill: #000000; font-style: italic; }
    </style>
  </defs>

  <!-- Trapezium Tile (Left) -->
  <g transform="translate(50, 80)">
    <!-- Base is two equilateral triangles side by side, top is one -->
    <!-- Scale: side = 50 -->
    <!-- Triangle 1: (0, 86.6) to (50, 0) to (100, 86.6) -->
    <!-- Triangle 2: (50, 0) to (100, 86.6) to (150, 0) -->
    <polygon points="0,86.6 50,0 100,86.6 150,0 100,86.6 50,86.6" class="tile-fill" />
    <path d="M 0,86.6 L 50,0 L 100,86.6 L 150,0 M 50,86.6 L 100,86.6" class="tile-line" />
    <polygon points="0,86.6 50,0 150,0 100,86.6" class="tile-boundary" />
    <text x="55" y="110" class="label">Trapezium Tile</text>
    <!-- Label side length 1 -->
    <text x="18" y="38" class="label" style="font-size: 12px;">1</text>
    <text x="98" y="38" class="label" style="font-size: 12px;">1</text>
    <text x="45" y="78" class="label" style="font-size: 12px;">1</text>
  </g>

  <!-- Shape ABCD (Right) - Triangle of side 3 with 1 corner removed -->
  <g transform="translate(260, 50)">
    <!-- Equilateral triangle side 150, corner of side 50 removed -->
    <!-- Large Triangle Vertices: Top (75, 0), Bottom-Left (0, 130), Bottom-Right (150, 130) -->
    <!-- Remove top corner of side 50: 
         The top vertex of large triangle is (75, 0).
         The top triangle vertex at side 50 goes from (75, 0) to (50, 43.3) and (100, 43.3).
         So the shape has vertices:
         A: (50, 43.3)
         B: (0, 130)
         C: (150, 130)
         D: (100, 43.3)
    -->
    <polygon points="50,43.3 0,130 150,130 100,43.3" class="tile-fill" />
    
    <!-- Grid inside the shape to show the tile structure -->
    <!-- Horizontal lines -->
    <line x1="25" y1="86.6" x2="125" y2="86.6" class="grid-line" />
    
    <!-- Diagonal lines (parallel to AC) -->
    <line x1="50" y1="130" x2="100" y2="43.3" class="grid-line" />
    <line x1="100" y1="130" x2="75" y2="86.6" class="grid-line" />
    
    <!-- Diagonal lines (parallel to BD) -->
    <line x1="100" y1="130" x2="50" y2="43.3" class="grid-line" />
    <line x1="50" y1="130" x2="75" y2="86.6" class="grid-line" />

    <polygon points="50,43.3 0,130 150,130 100,43.3" class="tile-boundary" stroke-width="2.5" />
    
    <!-- Removed corner dashed line -->
    <polygon points="75,0 50,43.3 100,43.3" stroke="#000000" stroke-width="1.5" stroke-dasharray="3,3" fill="none" />

    <!-- Labels -->
    <text x="35" y="38" class="label-italic">D</text>
    <text x="108" y="38" class="label-italic">C</text>
    <text x="-15" y="145" class="label-italic">A</text>
    <text x="155" y="145" class="label-italic">B</text>

    <!-- Side lengths -->
    <text x="-25" y="85" class="label">2<sup>n</sup></text>
    <text x="65" y="150" class="label">2<sup>n</sup></text>
    <text x="68" y="33" class="label" style="font-size: 12px;">1</text>
  </g>
</svg>
"""
    return svg

def create_q14_parallelogram_svg():
    # Parallelogram OACB with OA=a, OB=b, OM = 1/5 OA, P on MB such that MP = 1/6 MB
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 300" width="100%" height="100%">
  <defs>
    <style>
      .vector { stroke: #000000; stroke-width: 2.5; fill: none; }
      .line { stroke: #000000; stroke-width: 1.5; fill: none; }
      .dashed-line { stroke: #000000; stroke-width: 1.5; stroke-dasharray: 4,4; fill: none; }
      .label { font-family: 'Times New Roman', Times, serif; font-size: 18px; fill: #000000; }
      .label-italic { font-family: 'Times New Roman', Times, serif; font-size: 18px; fill: #000000; font-style: italic; }
      .point { fill: #000000; }
    </style>
    <marker id="arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#000000" />
    </marker>
    <marker id="mid-arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#000000" />
    </marker>
  </defs>

  <!-- Parallelogram Vertices: O(50, 250), A(300, 250), B(150, 70), C(400, 70) -->
  <!-- Draw edges -->
  <line x1="50" y1="250" x2="300" y2="250" class="vector" marker-end="url(#arrow)" />
  <line x1="50" y1="250" x2="150" y2="70" class="vector" marker-end="url(#arrow)" />
  <line x1="150" y1="70" x2="400" y2="70" class="line" />
  <line x1="300" y1="250" x2="400" y2="70" class="line" />

  <!-- Diagonal OC -->
  <line x1="50" y1="250" x2="400" y2="70" class="dashed-line" />

  <!-- Point M on OA: OM = 1/5 OA. M is at (100, 250) -->
  <circle cx="100" cy="250" r="3" class="point" />
  <line x1="100" y1="250" x2="150" y2="70" class="line" />

  <!-- Point P is on MB: MP = 1/6 MB. 
       M(100, 250), B(150, 70).
       Vector MB = (50, -180).
       P = M + 1/6 MB = (100 + 8.33, 250 - 30) = (108.33, 220).
       Let's check if it lies on OC:
       OC goes from O(50, 250) to C(400, 70).
       Vector OC = (350, -180).
       OP = 1/6 OC = (58.33, -30).
       P = O + OP = (50 + 58.33, 250 - 30) = (108.33, 220).
       It matches PERFECTLY!
  -->
  <circle cx="108.33" cy="220" r="4.5" class="point" />

  <!-- Labels -->
  <text x="35" y="270" class="label-italic">O</text>
  <text x="310" y="270" class="label-italic">A</text>
  <text x="135" y="60" class="label-italic">B</text>
  <text x="410" y="65" class="label-italic">C</text>
  <text x="95" y="270" class="label-italic">M</text>
  <text x="118" y="215" class="label-italic">P</text>

  <!-- Vector labels -->
  <!-- a on OA -->
  <text x="180" y="270" class="label" style="font-weight: bold;">a</text>
  <!-- b on OB -->
  <text x="80" y="160" class="label" style="font-weight: bold;">b</text>

</svg>
"""
    return svg

def main():
    q11_dir = "/Users/matthew/Digital Maths Tutoring/digital-dr-du/question_bank/Sydney_Boys_2024_Ext2_Trial/Q11"
    q14_dir = "/Users/matthew/Digital Maths Tutoring/digital-dr-du/question_bank/Sydney_Boys_2024_Ext2_Trial/Q14"
    os.makedirs(q11_dir, exist_ok=True)
    os.makedirs(q14_dir, exist_ok=True)

    with open(os.path.join(q11_dir, "Q11_solution_diagram.svg"), "w") as f:
        f.write(create_q11_argand_svg())
    print("Generated Q11 Argand diagram!")

    with open(os.path.join(q14_dir, "Q14_diagram_1.svg"), "w") as f:
        f.write(create_q14_trapezium_svg())
    with open(os.path.join(q14_dir, "Q14_diagram_2.svg"), "w") as f:
        f.write(create_q14_parallelogram_svg())
    print("Generated Q14 diagrams!")

if __name__ == "__main__":
    main()
