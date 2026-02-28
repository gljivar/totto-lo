from collections import Counter
import statistics

class LottoAnalyzer:
    """Analyzes lotto results and proposes next numbers"""
    
    def __init__(self, max_number=49):
        self.max_number = max_number
    
    def analyze_results(self, results):
        """
        Analyze historical results and return statistics and predictions.
        Results format: [{'date': '...', 'numbers': [...]}, ...]
        """
        if not results:
            return {}
        
        # Flatten all numbers from all draws
        all_numbers = []
        for result in results:
            all_numbers.extend(result['numbers'])
        
        # Calculate frequency of each number
        frequency = Counter(all_numbers)
        
        # Get statistics
        stats = {
            'total_draws': len(results),
            'frequency': dict(frequency),
            'most_common': frequency.most_common(10),
            'least_common': frequency.most_common(self.max_number)[-10:],
        }
        
        return stats
    
    def propose_numbers(self, results, count=6):
        """
        Propose next numbers based on analysis.
        Uses multiple strategies and combines them.
        """
        if not results:
            return list(range(1, count + 1))
        
        stats = self.analyze_results(results)
        frequency = stats['frequency']
        
        # Get all numbers that appeared in results
        appeared_numbers = set(frequency.keys())
        not_appeared = [n for n in range(1, self.max_number + 1) if n not in appeared_numbers]
        
        # Strategy 1: Frequent numbers (hot numbers)
        sorted_by_freq = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
        hot_numbers = [num for num, _ in sorted_by_freq[:15]]
        
        # Strategy 2: Less frequent but appeared numbers (due for draw)
        due_numbers = [num for num, _ in sorted_by_freq[-5:]]
        
        # Strategy 3: Numbers never appeared (cold numbers for variety)
        cold_numbers = not_appeared[:5] if not_appeared else []
        
        # Combine predictions
        candidates = []
        
        # Add top frequent numbers
        candidates.extend(hot_numbers[:3])
        
        # Add some due numbers
        candidates.extend(due_numbers[:2])
        
        # Add cold numbers
        candidates.extend(cold_numbers[:1])
        
        # Remove duplicates and limit
        proposed = list(dict.fromkeys(candidates))[:count]
        
        # Fill remaining with random from middle numbers if needed
        if len(proposed) < count:
            middle_numbers = [n for n in range(1, self.max_number + 1) 
                            if n not in proposed and n not in hot_numbers[:3]]
            proposed.extend(middle_numbers[:count - len(proposed)])
        
        return sorted(proposed[:count])
    
    def get_analysis_summary(self, results):
        """Return a summary of analysis for display"""
        stats = self.analyze_results(results)
        proposed = self.propose_numbers(results)
        
        summary = {
            'total_draws_analyzed': stats['total_draws'],
            'most_frequent_numbers': [num for num, _ in stats['most_common'][:5]],
            'least_frequent_numbers': [num for num, _ in stats['least_common'][:5]],
            'proposed_numbers': proposed,
            'frequency_data': stats['frequency'],
        }
        
        return summary
