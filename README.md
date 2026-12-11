# Collaboration and Connection Within Spotify
A CSE project created to analyze and visualize Spotify streaming and API data.

## How to Use

### Installation
From the project's root directory, run the following command in your terminal:
```
pip install .
```

This will install the following libraries:
```toml
dependencies = [
    "flake8>=7.5.0",
    "infomap>=2.16.1",
    "matplotlib>=3.11.2",
    "networkx>=3.7",
    "pandas>=3.1.1",
    "python-dotenv>=1.2.4",
    "pyvis>=0.3.2",
    "requests>=2.34.2",
    "scipy>=1.18.1",
    "seaborn>=0.13.2",
]
```
### If you are a CSE TA
To recreate the conditions of the report, download `cache.zip` and `Spotify Extended Streaming History.zip` from Gradescope. Extract into the root directory of the project. The root directory should appear as the following:
```zsh
.
├── README.md
├── Spotify Extended Streaming History/
├── cache/
├── lib/
├── pyproject.toml
├── src
└── uv.lock
```
Proceed to [Running](#running) for information on how to run the project.

### If you are **NOT** a CSE TA
Download your Extended Streaming History from Spotify, and extract it into root directory of the project.
```zsh
.
├── README.md
├── Spotify Extended Streaming History/
├── lib/
├── pyproject.toml
├── src
└── uv.lock
```
Proceed to [Running](#running) for information on how to run the project.

### Running
From the **root directory** of the project, run
```zsh
python src/music_network/__init__.py
```