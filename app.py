"""
Flask web application for Reddit Search Engine
"""
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
import sys

# Add the PyLucene directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'Part A.2 - Indexing using PyLucene'))

# Try to import search services, but handle if they're not available
try:
    from search_service import PyLuceneSearchService
    PYLUCENE_AVAILABLE = True
except ImportError as e:
    print(f"Warning: PyLucene not available: {e}")
    print("PyLucene search will be disabled. Install PyLucene to enable it.")
    PyLuceneSearchService = None
    PYLUCENE_AVAILABLE = False

try:
    from bert_search_service import BERTSearchService
    BERT_AVAILABLE = True
except ImportError as e:
    print(f"Warning: BERT search not available: {e}")
    print("BERT search will be disabled.")
    BERTSearchService = None
    BERT_AVAILABLE = False

app = Flask(__name__)
CORS(app)

# Initialize search services
pylucene_service = None
bert_service = None

# Configuration
INDEX_DIR = 'Part A.2 - Indexing using PyLucene/reddit_lucene_index/'
DATA_DIR = 'Part A.1 - Praw Crawler'  # Directory containing reddit_batch_*.txt files

def init_services():
    """Initialize search services"""
    global pylucene_service, bert_service
    
    # Initialize PyLucene service
    if PYLUCENE_AVAILABLE and PyLuceneSearchService:
        try:
            if os.path.exists(INDEX_DIR):
                pylucene_service = PyLuceneSearchService(INDEX_DIR)
                print("PyLucene service initialized")
            else:
                print(f"Warning: Index directory not found: {INDEX_DIR}")
                print("PyLucene search will not be available until index is created.")
        except Exception as e:
            print(f"Error initializing PyLucene service: {e}")
            print("PyLucene search will not be available.")
    else:
        print("PyLucene is not installed. PyLucene search will not be available.")
    
    # Initialize BERT service
    if BERT_AVAILABLE and BERTSearchService:
        try:
            # Find data files
            data_files_dir = None
            if os.path.exists(DATA_DIR):
                # Check if there are reddit_batch files in the crawler directory
                try:
                    for file in os.listdir(DATA_DIR):
                        if file.startswith('reddit_batch_') and file.endswith('.txt'):
                            data_files_dir = DATA_DIR
                            break
                except PermissionError:
                    print(f"Permission denied accessing {DATA_DIR}")
            
            if data_files_dir:
                print(f"Loading BERT service with data from: {data_files_dir}")
                bert_service = BERTSearchService(data_dir=data_files_dir)
                print("BERT service initialized")
            else:
                print(f"Warning: No Reddit data files found in {DATA_DIR}")
                print("BERT service will be available but needs data files to search")
                # Initialize without data - can load later
                bert_service = BERTSearchService()
        except Exception as e:
            print(f"Error initializing BERT service: {e}")
            print("BERT search will not be available")
    else:
        print("BERT dependencies not available. BERT search will not be available.")

@app.route('/')
def index():
    """Render the main search page"""
    return render_template('index.html')

@app.route('/api/search', methods=['POST'])
def search():
    """Handle search requests"""
    data = request.json
    query = data.get('query', '').strip()
    engine = data.get('engine', 'pylucene')  # 'pylucene' or 'bert'
    top_k = data.get('top_k', 10)
    
    if not query:
        return jsonify({'error': 'Query is required'}), 400
    
    results = []
    total_results = 0
    
    try:
        if engine == 'pylucene':
            if not pylucene_service:
                return jsonify({'error': 'PyLucene service not available. Please install PyLucene and create an index.'}), 503
            results = pylucene_service.search(query, top_k=top_k)
            total_results = pylucene_service.get_total_documents()
        elif engine == 'bert':
            if not bert_service:
                return jsonify({'error': 'BERT service not available. Please ensure data files exist and BERT dependencies are installed.'}), 503
            results = bert_service.search(query, top_k=top_k)
            total_results = bert_service.get_total_documents()
        else:
            return jsonify({'error': 'Invalid search engine'}), 400
        
        return jsonify({
            'results': results,
            'total_results': total_results,
            'query': query,
            'engine': engine
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/status', methods=['GET'])
def status():
    """Get status of search services"""
    return jsonify({
        'pylucene_available': pylucene_service is not None,
        'bert_available': bert_service is not None,
        'pylucene_documents': pylucene_service.get_total_documents() if pylucene_service else 0,
        'bert_documents': bert_service.get_total_documents() if bert_service else 0
    })

if __name__ == '__main__':
    print("Initializing Reddit Search Engine...")
    init_services()
    print("Starting Flask server...")
    app.run(debug=True, host='0.0.0.0', port=5000)

