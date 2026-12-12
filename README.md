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
# ***If you are a CSE TA***
To recreate the conditions of the report, download `cache.zip`, `Spotify Extended Streaming History.zip`, and `.env` from the `datalink.md` file in Gradescope. Extract the zip files into the root directory of the project, and place `.env` into the `src/music-network` folder. The root directory should appear as the following:
```zsh
.
├── README.md
├── Spotify Extended Streaming History/
├── cache/
├── lib/
├── pyproject.toml
├── src/
    ├── music-network/
        ├── .env
└── uv.lock
```
Proceed to [Running](#running) for information on how to run the project.

### If you are **NOT** a CSE TA
Download your Extended Streaming History from Spotify, and extract it into root directory of the project.
Create a .env file with the following format in the `src/music-network` folder.
```python
CLIENT_ID = your_client_id
CLIENT_SECRET = your_client_secret
```
You should now have the following directory structure:
```zsh
.
├── README.md
├── Spotify Extended Streaming History/
├── cache/
├── lib/
├── pyproject.toml
├── src/
    ├── music-network/
        ├── .env
└── uv.lock
```
Proceed to [Running](#running) for information on how to run the project.

### Running
# ***If you are a CSE TA***: 
Update `__init__.py`
```
cache_requests_only = False 
```
to
```
cache_requests_only = True 
```
to only request data from the cache. ***This will prevent rate limiting and recreate the results of the report.***

From the **root directory** of the project, run
```zsh
python src/music_network/__init__.py
```

### File Descriptions
`.env`: Stores environment variables for Spotify API authentication  
`__init__.py`: Main file that calls modules  
`api.py`: Creates API calls and interprets responses  
`cache.py`: Middle-layer module that handles caching of API calls to improve speed and prevent rate limiting  
`collaboration.py`: Creates Pandas dataframes representing collaborations between artists.  
`data.py`: Creates classes to represent API data structures  
`history.py`: Manages loading and summarization of streaming history data  
`network.py`: Manages network creation, exporting, and analysis  
`test.py`: Testing functionality for modules  
`visualize.py`: Data visualization functions
