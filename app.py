from flask import Flask, render_template, request
from googlesearch import search

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['GET'])
def search_results():
    query = request.args.get('q')
    results = []
    if query:
        # Fetching search results from the internet
        try:
            # googlesearch-python returns SearchResult objects when advanced=True
            for result in search(query, num_results=10, advanced=True):
                results.append({
                    'url': result.url,
                    'title': result.title,
                    'description': result.description
                })
        except Exception as e:
            print(f"Error during search: {e}")

    # Fallback to simple if advanced doesn't work or returns nothing
    if not results and query:
        try:
            for result in search(query, num_results=10):
                results.append({
                    'url': result,
                    'title': result,
                    'description': ''
                })
        except Exception as e:
            print(f"Error during simple search: {e}")

    # Mock results if still empty (for demonstration purposes if Google blocks)
    if not results and query:
        results = [
            {'url': 'https://www.python.org', 'title': 'Welcome to Python.org', 'description': 'The official home of the Python Programming Language.'},
            {'url': 'https://flask.palletsprojects.com', 'title': 'Flask | The Pallets Projects', 'description': 'Flask is a lightweight WSGI web application framework.'},
            {'url': 'https://en.wikipedia.org/wiki/Flask_(web_framework)', 'title': 'Flask (web framework) - Wikipedia', 'description': 'Flask is a micro web framework written in Python.'}
        ]

    return render_template('results.html', query=query, results=results)

if __name__ == '__main__':
    app.run(debug=True, port=3000)
