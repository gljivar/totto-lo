#!/bin/bash

# Test script for Polish Lotto Analyzer

echo "🎰 Polish Lotto Analyzer - Test Script"
echo "======================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Run setup first."
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

echo "✅ Testing imports..."
python3 -c "
import sys
try:
    from lotto_fetcher import LottoFetcher
    from lotto_analyzer import LottoAnalyzer
    print('   ✓ lotto_fetcher imported successfully')
    print('   ✓ lotto_analyzer imported successfully')
    
    # Test fetcher
    fetcher = LottoFetcher()
    results = fetcher.fetch_results(limit=5)
    print(f'   ✓ Fetched {len(results)} sample results')
    
    # Test analyzer
    analyzer = LottoAnalyzer()
    summary = analyzer.get_analysis_summary(results)
    print(f'   ✓ Generated predictions: {summary[\"proposed_numbers\"]}')
    
    print('')
    print('✅ All tests passed!')
except Exception as e:
    print(f'❌ Error: {e}')
    sys.exit(1)
"
