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
        Returns list of dicts with number and explanation.
        """
        if not results:
            return [{'number': n, 'explanation': 'Default number'} for n in range(1, count + 1)]
        
        stats = self.analyze_results(results)
        frequency = stats['frequency']
        
        # Get all numbers that appeared in results
        appeared_numbers = set(frequency.keys())
        not_appeared = [n for n in range(1, self.max_number + 1) if n not in appeared_numbers]
        
        # Strategy 1: Frequent numbers (hot numbers)
        sorted_by_freq = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
        hot_numbers = [(num, freq) for num, freq in sorted_by_freq[:15]]
        
        # Strategy 2: Less frequent but appeared numbers (due for draw)
        due_numbers = [(num, freq) for num, freq in sorted_by_freq[-5:]]
        
        # Strategy 3: Numbers never appeared (cold numbers for variety)
        cold_numbers = not_appeared[:5] if not_appeared else []
        
        # Combine predictions with explanations
        proposed_with_reasons = []
        
        # Add top frequent numbers
        for num, freq in hot_numbers[:3]:
            proposed_with_reasons.append({
                'number': num,
                'explanation': f'Hot number - appeared {freq} times'
            })
        
        # Add some due numbers
        for num, freq in due_numbers[:2]:
            proposed_with_reasons.append({
                'number': num,
                'explanation': f'Due number - appeared {freq} times (overdue)'
            })
        
        # Add cold numbers
        for num in cold_numbers[:1]:
            proposed_with_reasons.append({
                'number': num,
                'explanation': 'Cold number - never appeared (diversity)'
            })
        
        # Remove duplicates and limit
        seen = set()
        proposed = []
        for item in proposed_with_reasons:
            if item['number'] not in seen:
                proposed.append(item)
                seen.add(item['number'])
        
        proposed = proposed[:count]
        
        # Fill remaining with random from middle numbers if needed
        if len(proposed) < count:
            middle_numbers = [n for n in range(1, self.max_number + 1) 
                            if n not in seen and n not in [num for num, _ in hot_numbers[:3]]]
            for num in middle_numbers[:count - len(proposed)]:
                freq = frequency.get(num, 0)
                proposed.append({
                    'number': num,
                    'explanation': f'Balanced number - appeared {freq} times'
                })
        
        # Sort by number
        proposed = sorted(proposed[:count], key=lambda x: x['number'])
        return proposed
    
    def get_number_combinations(self, results):
        """
        For each number, find the 4 most common numbers that appear with it in the same draw.
        Returns a dict: {number: [(co_number, count), ...]}
        """
        if not results:
            return {}
        
        # Dictionary to store co-occurrences
        co_occurrences = {}
        
        # Initialize for all numbers
        for num in range(1, self.max_number + 1):
            co_occurrences[num] = Counter()
        
        # Build co-occurrence counts
        for result in results:
            numbers = result['numbers']
            for num in numbers:
                # Count all other numbers in this draw
                for other_num in numbers:
                    if other_num != num:
                        co_occurrences[num][other_num] += 1
        
        # Convert to sorted lists with top 4
        result = {}
        for num in range(1, self.max_number + 1):
            top_4 = co_occurrences[num].most_common(4)
            result[num] = top_4
        
        return result
    
    def get_analysis_summary(self, results):
        """Return a summary of analysis for display"""
        stats = self.analyze_results(results)
        proposed = self.propose_numbers(results)
        combinations = self.get_number_combinations(results)
        
        # Include occurrence counts for common and least common numbers
        most_common_with_counts = [
            {'number': num, 'count': count} 
            for num, count in stats['most_common'][:5]
        ]
        least_common_with_counts = [
            {'number': num, 'count': count} 
            for num, count in stats['least_common'][:5]
        ]
        
        summary = {
            'total_draws_analyzed': stats['total_draws'],
            'most_frequent_numbers': most_common_with_counts,
            'least_frequent_numbers': least_common_with_counts,
            'proposed_numbers': proposed,
            'frequency_data': stats['frequency'],
            'number_combinations': combinations,
        }
        
        return summary
