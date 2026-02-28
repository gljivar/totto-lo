from flask import Flask, render_template, jsonify
from lotto_fetcher import LottoFetcher
from lotto_analyzer import LottoAnalyzer
from datetime import datetime
import json

app = Flask(__name__)

# Initialize fetcher and analyzer
fetcher = LottoFetcher()
analyzer = LottoAnalyzer()


@app.route('/')
def index():
    """Main page showing results and predictions"""
    try:
        # Fetch full history for analysis
        all_results = fetcher.fetch_results(limit=5000)
        
        if not all_results:
            # No data available
            return render_template('no_data.html', last_update=datetime.now().strftime('%Y-%m-%d %H:%M:%S')), 503
        
        # Analyze using full history
        summary = analyzer.get_analysis_summary(all_results)
        
        # But show only the last 20 results in the UI
        recent_results = all_results[:20]
        
        # Prepare data for template
        page_data = {
            'results': recent_results,
            'summary': summary,
            'last_update': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        }
        
        return render_template('index.html', data=page_data)
    except Exception as e:
        return render_template('error.html', error=str(e)), 500


@app.route('/api/refresh')
def refresh_data():
    """API endpoint to refresh data"""
    try:
        # Fetch full history for analysis
        all_results = fetcher.fetch_results(limit=5000)
        summary = analyzer.get_analysis_summary(all_results)
        
        # Return only the last 20 results
        recent_results = all_results[:20]
        
        return jsonify({
            'success': True,
            'results': recent_results,
            'summary': summary,
            'last_update': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
        }), 500


@app.route('/api/analysis')
def get_analysis():
    """API endpoint for detailed analysis"""
    try:
        # Use full history for comprehensive analysis
        results = fetcher.fetch_results(limit=5000)
        
        if not results:
            return jsonify({'error': 'No results found'}), 404
        
        stats = analyzer.analyze_results(results)
        
        # Convert frequency counter to sortable list
        frequency_list = sorted(stats['frequency'].items(), key=lambda x: x[1], reverse=True)
        
        return jsonify({
            'total_draws': stats['total_draws'],
            'most_common': [{'number': num, 'count': count} for num, count in stats['most_common']],
            'frequency_by_number': [{'number': num, 'count': count} for num, count in frequency_list],
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    return render_template('error.html', error='Page not found'), 404


@app.errorhandler(500)
def internal_error(error):
    return render_template('error.html', error='Internal server error'), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
