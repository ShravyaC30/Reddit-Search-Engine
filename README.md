# Reddit Search Engine

A comprehensive search engine project that crawls Reddit posts using the PRAW (Python Reddit API Wrapper) and indexes them using Apache Lucene via PyLucene for efficient search capabilities.

##  Project Overview

This project consists of three main components:
1. **Part A.1 - PRAW Crawler**: Crawls Reddit posts from specified subreddits and stores them in structured JSON format
2. **Part A.2 - Indexing using PyLucene**: Indexes the crawled Reddit data using Apache Lucene for fast and efficient search operations
3. **Web Frontend**: A Flask-based web application with a user-friendly interface to search Reddit posts using both PyLucene and BERT semantic search

##  Features

### Crawler Features
- **Multi-subreddit crawling**: Crawl posts from multiple subreddits sequentially
- **Duplicate detection**: Tracks processed post IDs to avoid duplicates
- **Image downloading**: Automatically downloads images from image posts
- **Comment extraction**: Fetches and stores comments for each post
- **Batch file management**: Automatically splits data into multiple files when size threshold is reached (~10 MB per file)
- **Comprehensive logging**: Detailed logging of all operations
- **Metadata extraction**: Captures post metadata including scores, upvote ratios, flairs, and more

### Indexing & Search Features
- **Full-text indexing**: Indexes post titles, bodies, and comments
- **Multiple query types**: Supports various search query types:
  - Boolean queries (AND/OR operations)
  - Boosting queries (term importance weighting)
  - Proximity queries (phrase search with slop)
  - Range queries (date/numeric ranges)
  - Wildcard queries (pattern matching)
- **BM25 similarity**: Uses BM25 algorithm for relevance scoring
- **Multi-file indexing**: Can index multiple Reddit data files from a directory
- **Dual search engines**: Supports both PyLucene (keyword-based) and BERT (semantic) search
- **Web interface**: User-friendly web UI for searching and comparing results

### Frontend Features
- **Interactive search interface**: Clean, modern web UI for searching Reddit posts
- **Dual engine support**: Switch between PyLucene and BERT search engines
- **Real-time results**: Instant search results with scores and snippets
- **Result comparison**: View results from both search engines side-by-side
- **Responsive design**: Works on desktop and mobile devices

##  Project Structure

```
Reddit-Search-Engine/
│
├── Part A.1 - Praw Crawler/
│   ├── crawl_reddit.py          # Main crawler script
│   ├── cleanup.py                # Cleanup utility for removing crawled data
│   ├── requirements.txt          # Python dependencies
│   ├── Start-Crawling.bat        # Windows batch script to start crawling
│   └── Start-Crawling.sh         # Linux/Mac shell script to start crawling
│
├── Part A.2 - Indexing using PyLucene/
│   ├── index_reddit.py           # Advanced indexing with multiple query types
│   ├── pylucene.py               # Basic indexing implementation
│   ├── search_service.py         # PyLucene search service wrapper
│   └── bert_search_service.py    # BERT semantic search service
│
├── templates/
│   └── index.html                # Web frontend HTML template
│
├── static/
│   ├── css/
│   │   └── style.css             # Frontend styles
│   └── js/
│       └── app.js                # Frontend JavaScript
│
├── app.py                        # Flask web application
├── requirements_frontend.txt     # Frontend dependencies
└── README.md                     # This file
```

##  Prerequisites

### For Part A.1 (Crawler)
- Python 3.6 or higher
- Reddit API credentials (client_id, client_secret, user_agent)
- Internet connection

### For Part A.2 (Indexing)
- Python 3.6 or higher
- Java Development Kit (JDK) 8 or higher
- PyLucene installed and configured
- Apache Lucene (included with PyLucene)

##  Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Reddit-Search-Engine
```

### 2. Install Python Dependencies

#### For Part A.1 (Crawler)
```bash
cd "Part A.1 - Praw Crawler"
pip install -r requirements.txt
```

The requirements include:
- `praw==7.8.1` - Python Reddit API Wrapper
- `requests` - For downloading images (usually included with Python)

#### For Part A.2 (Indexing)
PyLucene installation varies by platform. Refer to the [PyLucene documentation](http://lucene.apache.org/pylucene/) for installation instructions.

**Note**: PyLucene requires Java to be installed and properly configured.

#### For Web Frontend
```bash
pip install -r requirements_frontend.txt
```

The frontend requirements include:
- `Flask==3.0.0` - Web framework
- `flask-cors==4.0.0` - CORS support
- `sentence-transformers==2.2.2` - For BERT semantic search
- `torch>=2.0.0` - PyTorch for BERT models
- `numpy>=1.24.0` - Numerical operations

### 3. Configure Reddit API Credentials

Create a `credentials.json` file in the `Part A.1 - Praw Crawler/` directory with the following structure:

```json
{
    "client_id": "your_client_id",
    "client_secret": "your_client_secret",
    "user_agent": "your_user_agent",
    "username": "your_username"
}
```

To get Reddit API credentials:
1. Go to https://www.reddit.com/prefs/apps
2. Click "create another app" or "create app"
3. Select "script" as the app type
4. Copy the client ID (under the app name) and client secret
5. Set a user agent (e.g., "RedditSearchEngine/1.0 by YourUsername")

##  Usage

### Part A.1: Crawling Reddit Posts

#### Option 1: Using the Start Scripts

**Windows:**
```bash
cd "Part A.1 - Praw Crawler"
Start-Crawling.bat
```
When prompted, enter space-separated subreddit names, or press Enter to use default subreddits.

**Linux/Mac:**
```bash
cd "Part A.1 - Praw Crawler"
chmod +x Start-Crawling.sh
./Start-Crawling.sh
```

#### Option 2: Direct Python Execution

**With custom subreddits:**
```bash
cd "Part A.1 - Praw Crawler"
python crawl_reddit.py technology programming Python
```

**With default subreddits:**
```bash
cd "Part A.1 - Praw Crawler"
python crawl_reddit.py
```

#### Default Subreddits
If no subreddits are specified, the crawler uses these default subreddits:
- technology, Android, iOS, gadgets, programming
- learnprogramming, webdev, Python, cybersecurity, techsupport
- DevOps, DataScience, MachineLearning, ArtificialIntelligence, Linux

#### Output Files
- `reddit_batch_1.txt`, `reddit_batch_2.txt`, ... - JSON files containing crawled posts
- `processed_ids.json` - Tracks processed post IDs to prevent duplicates
- `logs.txt` - Detailed logging of all operations
- `Assets/Images/` - Directory containing downloaded images

#### Configuration Options
You can modify these variables in `crawl_reddit.py`:
- `max_posts_to_save`: Maximum number of posts to collect (default: 15000)
- `FILE_SIZE_THRESHOLD`: File size limit before creating a new batch file (default: ~10 MB)
- `subreddits_list`: Default list of subreddits to crawl

### Part A.2: Indexing and Searching

#### Basic Indexing (`pylucene.py`)
```python
# Modify the json_file_path variable in the script
json_file_path = '/path/to/reddit_batch_1.txt'

# Run the script
python pylucene.py
```

#### Advanced Indexing (`index_reddit.py`)
```python
# Modify the data_directory variable to point to your Reddit data directory
data_directory = '/path/to/reddit_data'

# Run the script
python index_reddit.py
```

#### Query Examples

The `index_reddit.py` script includes examples of different query types:

**1. Boolean Query:**
```python
results = retrieve('reddit_lucene_index/', 'boolean', 
                   terms=[("ios", BooleanClause.Occur.MUST), 
                          ("android", BooleanClause.Occur.MUST)])
```

**2. Boosting Query:**
```python
results = retrieve('reddit_lucene_index/', 'boosting', 
                   query="ios^1.5 OR android")
```

**3. Proximity Query:**
```python
results = retrieve('reddit_lucene_index/', 'proximity', 
                   phrase=["ios", "android"], slop=4)
```

**4. Range Query:**
```python
results = retrieve('reddit_lucene_index/', 'range', 
                   field="mod_date", range=(20020101, 20030101))
```

**5. Wildcard Query:**
```python
results = retrieve('reddit_lucene_index/', 'wildcard', 
                   pattern="ios*android")
```

### Part A.3: Web Frontend

#### Starting the Web Application

1. **Ensure you have indexed data:**
   - Make sure you have created the Lucene index (see Part A.2)
   - Ensure Reddit data files (`reddit_batch_*.txt`) exist in the crawler directory

2. **Start the Flask server:**
   ```bash
   python app.py
   ```
   Or use the provided scripts:
   - Windows: `start_server.bat`
   - Linux/Mac: `chmod +x start_server.sh && ./start_server.sh`

3. **Access the web interface:**
   - Open your browser and navigate to: `http://localhost:5000`
   - You should see the Reddit Search Engine interface

#### Using the Web Interface

1. **Select Search Engine:**
   - Choose between **PyLucene** (keyword-based) or **BERT** (semantic search) using the radio buttons

2. **Enter Search Query:**
   - Type your search query in the input field
   - Click "Search" or press Enter to search

3. **View Results:**
   - Results are displayed with:
     - Post title
     - Relevance score
     - Snippet from post body and comments
   - Total number of results is shown at the top

4. **Navigation:**
   - **Top 10 Results**: Limits results to top 10
   - **Search**: Performs the search
   - **Clear**: Clears the search input and results

#### Frontend Configuration

You can modify the following in `app.py`:
- `INDEX_DIR`: Path to Lucene index directory (default: `Part A.2 - Indexing using PyLucene/reddit_lucene_index/`)
- `DATA_DIR`: Path to Reddit data files (default: `Part A.1 - Praw Crawler`)
- Server port (default: 5000)

#### BERT Search Setup

BERT search requires:
1. Reddit data files (`reddit_batch_*.txt`) in the crawler directory
2. First-time initialization will download the BERT model (may take a few minutes)
3. Document embeddings are created on first load (may take time depending on data size)

**Note**: BERT search is optional. If BERT service fails to initialize, PyLucene search will still work.

##  Cleanup

To remove all crawled data, logs, and images:

```bash
cd "Part A.1 - Praw Crawler"
python cleanup.py
```

This will delete:
- All `reddit_batch_*.txt` files
- `processed_ids.json`
- `logs.txt`
- All images in `Assets/Images/`

##  Data Structure

Each Reddit post is stored as a JSON object with the following structure:

```json
{
    "subreddit": "technology",
    "id": "post_id",
    "title": "Post Title",
    "author": "username",
    "body": "Post body text",
    "comments": [
        {
            "id": "comment_id",
            "author": "username",
            "body": "Comment text",
            "subreddit": "technology",
            "parent_id": "parent_id",
            "permalink": "/r/...",
            "author_flair_text": "flair",
            "created_utc": 1234567890,
            "score": 10,
            "is_submitter": false,
            "stickied": false,
            "edited": false,
            "distinguished": null
        }
    ],
    "flair_text": "flair",
    "permalink": "/r/technology/...",
    "url": "https://...",
    "image_path": "Assets/Images/post_id.jpg",
    "created_utc": 1234567890,
    "score": 100,
    "upvote_ratio": 0.95,
    "num_comments": 50,
    "is_self": true,
    "over_18": false,
    "spoiler": false,
    "locked": false,
    "stickied": false
}
```

##  Indexed Fields

The Lucene index includes the following searchable fields:
- **Title**: Post title (stored, not tokenized)
- **Body**: Post body text (stored, tokenized, with positions)
- **Comments**: All comment bodies concatenated (stored, tokenized, with positions)
- **mod_date**: Modification date (for range queries)

##  Configuration

### Crawler Settings
- **File Size Threshold**: 9.5 MB (configurable in `crawl_reddit.py`)
- **Max Posts**: 15,000 posts (configurable)
- **Posts per Subreddit**: Up to 990 top posts per subreddit

### Indexing Settings
- **Analyzer**: StandardAnalyzer (handles tokenization, lowercasing, stop words)
- **Similarity**: BM25Similarity (default in Lucene)
- **Top K Results**: 10 results per query (configurable)

##  Notes

- The crawler respects Reddit's rate limits and API guidelines
- Images are only downloaded for posts with direct image URLs (.jpg, .png, .gif, .jpeg, .webp)
- The crawler skips posts that have already been processed (based on post ID)
- Indexing supports multiple data files from a directory
- All timestamps are stored in UTC format
- The project uses sequential crawling to avoid overwhelming Reddit's API

##  Troubleshooting

### Common Issues

1. **PyLucene Import Error**
   - Ensure Java JDK is installed and `JAVA_HOME` is set
   - Verify PyLucene is properly installed for your Python version

2. **Reddit API Authentication Error**
   - Verify `credentials.json` exists and contains valid credentials
   - Check that the user_agent follows Reddit's guidelines

3. **File Not Found Errors**
   - Ensure you're running scripts from the correct directory
   - Check that data files exist before indexing

4. **Memory Issues**
   - Reduce `max_posts_to_save` if running out of memory
   - Process files in smaller batches



## 🔗 Resources

- [PRAW Documentation](https://praw.readthedocs.io/)
- [Apache Lucene Documentation](https://lucene.apache.org/)
- [PyLucene Documentation](http://lucene.apache.org/pylucene/)
- [Reddit API Documentation](https://www.reddit.com/dev/api/)


