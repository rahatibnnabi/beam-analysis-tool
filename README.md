# Beam Analysis Tool (v1.0.0)

A desktop application for structural engineers and students to easily calculate and visualize Shear Force Diagrams (SFD) and Bending Moment Diagrams (BMD) for simply supported beams.

[![Demo Video](https://img.youtube.com/vi/LoqDQa-o-UA/0.jpg)](https://www.youtube.com/watch?v=LoqDQa-o-UA)

*Click the image above to watch the demo video*

## Features

- **Interactive GUI**: User-friendly interface for inputting beam properties and loads
- **Complete Analysis**: Calculate support reactions, shear forces, and bending moments
- **Visual Results**: Generate clear, professional diagrams for:
  - Shear Force Diagrams (SFD)
  - Bending Moment Diagrams (BMD)
- **Support for Multiple Load Types**:
  - Point loads at any position
  - Distributed loads (uniform and linearly varying)
  - Applied moments
- **Flexible Configuration**:
  - Variable support positions
  - Customizable units for length and force
- **Cross-Platform**: Works on Windows, macOS, and Linux

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Method 1: From Source
1. Clone this repository:
   ```
   git clone https://github.com/rahatibnnabi/beam-analysis-tool
   ```

2. Navigate to the project directory:
   ```
   cd beam-analysis-tool
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Run the application:
   ```
   python src/main.py
   ```

### Method 2: Download Pre-built Binary
- Download the latest release from the [Releases page](https://github.com/rahatibnnabi/beam-analysis-tool/releases)
- Extract the archive and run the executable file

## Usage

1. **Define Units**: Set your preferred units for length and force
2. **Set Beam Geometry**: Enter the beam length and support positions
3. **Define Loads**:
   - Point loads as pairs of magnitude and position
   - Distributed loads as sets of start magnitude, end magnitude, start position, end position
   - Moments as pairs of magnitude and position
4. **Run Analysis**: Click the "Run" button to generate results
5. **View Results**: Three windows will appear showing:
   - Reaction forces and maximum values
   - Shear Force Diagram
   - Bending Moment Diagram

## Input Format and Sign Convention

### Input Format
- **Beam Length**: Single value (e.g., `10`)
- **Support Positions**: Two values for left and right supports (e.g., `0 8`)
- **Point Loads**: Pairs of magnitude and position (e.g., `5 3 -2 7`)
- **Distributed Loads**: Sets of start magnitude, end magnitude, start position, end position (e.g., `2 2 3 5 -3 -1 6 8`)
- **Moments**: Pairs of magnitude and position (e.g., `10 4`)

### Sign Convention
- **Forces**: Downward positive, upward negative
- **Moments**: Clockwise positive, counter-clockwise negative
- **Positions**: Measured from the left face of the beam

## Creating Executable

To create a standalone executable for your platform:

```shell
# Windows
python scripts/build.py

# OR use PyInstaller directly
pyinstaller --icon=src/resources/icon/beam.ico --noconsole --name="Beam Analysis Tool" --add-data="src/resources;resources" src/main.py
```

Platform-specific commands:
```shell
# macOS
pyinstaller --icon=src/resources/icon/beam.icns --windowed --name="Beam Analysis Tool" --add-data="src/resources:resources" src/main.py

# Linux
pyinstaller --icon=src/resources/icon/beam.png --windowed --name="Beam Analysis Tool" --add-data="src/resources:resources" src/main.py
```

## Project History

This project originated in 2021 as a MATLAB assignment for the course **CE 206: Engineering Computation Sessional** at Bangladesh University of Engineering and Technology. Four undergraduate Civil Engineering students collaborated to develop an application that generates Shear Force and Bending Moment Diagrams for 2D structures.

Later, one of the team members, Rahat Ibn Nabi, reimplemented the project in Python to make it more accessible, open-source, and cross-platform by eliminating the MATLAB runtime requirements.

### Original Team Members
- Rahat Ibn Nabi
- Md. Sayem Noor Atul
- Md. Mizanur Rahman
- Md Tohed Bhuiyain

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Contact

For questions, feedback, or contributions, please contact:
- Rahat Ibn Nabi: [Telegram](https://t.me/rahatibnnabi)
- GitHub: [rahatibnnabi](https://github.com/rahatibnnabi)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/new-feature`
3. Commit your changes: `git commit -m 'Add some feature'`
4. Push to the branch: `git push origin feature/new-feature`
5. Submit a pull request



