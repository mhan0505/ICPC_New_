#!/usr/bin/env python3
"""
Comprehensive Subproblem Difficulty Scanner
Duyệt toàn bộ _output_md để tìm các subproblems quá dễ
"""

import re
from pathlib import Path
from collections import defaultdict
from typing import Dict
import json

class SubproblemDifficultyScanner:
    def __init__(self):
        self.base_dir = Path("d:\\ICPC_markdown")
        self.output_md_dir = self.base_dir / "_output_md"
        
        # Patterns để phát hiện subproblems dễ
        self.trivial_indicators = [
            # Input/Output cơ bản
            r'input.*parsing',
            r'read.*input',
            r'parse.*input',
            r'output.*formatting',
            r'print.*result',
            
            # Validation đơn giản
            r'validation',
            r'validate.*input',
            r'check.*constraints',
            r'verify.*solution',
            
            # Basic operations
            r'basic.*calculation',
            r'simple.*math',
            r'elementary.*operation',
            r'straightforward.*implementation',
            
            # Data structure cơ bản
            r'array.*initialization',
            r'list.*creation',
            r'data.*structure.*setup',
        ]
        
        # Patterns cho subproblems có ý nghĩa
        self.meaningful_indicators = [
            # Algorithms thực sự
            r'dynamic.*programming',
            r'graph.*algorithm',
            r'shortest.*path',
            r'tree.*traversal',
            r'binary.*search',
            r'divide.*and.*conquer',
            
            # Math phức tạp
            r'number.*theory',
            r'combinatorics',
            r'probability.*calculation',
            r'optimization',
            
            # Advanced concepts
            r'data.*structure.*design',
            r'complexity.*analysis',
            r'efficient.*algorithm',
        ]

    def analyze_subproblem_content(self, content: str) -> Dict:
        """Phân tích nội dung một subproblem"""
        content_lower = content.lower()
        
        analysis = {
            'is_trivial': False,
            'trivial_reasons': [],
            'meaningful_aspects': [],
            'difficulty_score': 50,  # Base score 0-100
            'content_length': len(content),
            'line_count': len(content.split('\n'))
        }
        
        # Check for trivial indicators
        trivial_count = 0
        for pattern in self.trivial_indicators:
            if re.search(pattern, content_lower):
                trivial_count += 1
                analysis['trivial_reasons'].append(pattern)
        
        # Check for meaningful indicators
        meaningful_count = 0
        for pattern in self.meaningful_indicators:
            if re.search(pattern, content_lower):
                meaningful_count += 1
                analysis['meaningful_aspects'].append(pattern)
        
        # Calculate difficulty score
        score = 50  # Base
        score -= trivial_count * 15  # Penalize trivial patterns
        score += meaningful_count * 20  # Reward meaningful patterns
        
        # Content length factor
        if len(content) < 800:
            score -= 10
            analysis['trivial_reasons'].append('very_short_content')
        elif len(content) > 2500:
            score += 5
        
        # Title analysis
        title_patterns = [
            r'input.*parsing',
            r'output.*formatting',
            r'validation',
            r'basic.*calculation'
        ]
        
        for pattern in title_patterns:
            if re.search(pattern, content_lower[:200]):  # Check first 200 chars
                score -= 20
                analysis['trivial_reasons'].append(f'trivial_title: {pattern}')
        
        # Ensure score is in valid range
        analysis['difficulty_score'] = max(0, min(100, score))
        
        # Determine if trivial
        if analysis['difficulty_score'] < 30 or trivial_count >= 2:
            analysis['is_trivial'] = True
        
        return analysis

    def scan_contest(self, contest_dir: Path) -> Dict:
        """Scan một contest folder"""
        contest_name = contest_dir.name
        problems = defaultdict(lambda: {'main': None, 'subproblems': []})
        
        # Tìm main problems và subproblems
        for file_path in contest_dir.iterdir():
            if not file_path.suffix == '.md':
                continue
            
            filename = file_path.name
            
            # Main problem: contest_name_problemX.md
            if '_problem' in filename:
                # Extract problem letter
                match = re.search(r'_problem([A-Z])\.md$', filename)
                if match:
                    problem_letter = match.group(1)
                    problems[problem_letter]['main'] = file_path
            
            # Subproblem: contest_name_X_number.md
            else:
                # Extract pattern: contest_name_letter_number.md
                match = re.search(r'_([A-Z])_(\d+)\.md$', filename)
                if match:
                    problem_letter, sub_number = match.groups()
                    problems[problem_letter]['subproblems'].append({
                        'file': file_path,
                        'number': int(sub_number),
                        'filename': filename
                    })
        
        # Sort subproblems
        for problem_data in problems.values():
            problem_data['subproblems'].sort(key=lambda x: x['number'])
        
        # Filter chỉ những problem có cả main và subproblems
        complete_problems = {k: v for k, v in problems.items() 
                           if v['main'] is not None and len(v['subproblems']) > 0}
        
        return {
            'contest_name': contest_name,
            'problems': complete_problems,
            'total_problems': len(complete_problems)
        }

    def analyze_problem_group(self, contest_name: str, problem_letter: str, problem_data: Dict) -> Dict:
        """Phân tích một nhóm main problem + subproblems"""
        result = {
            'contest': contest_name,
            'problem': problem_letter,
            'main_problem': None,
            'subproblems': [],
            'trivial_subproblems': [],
            'analysis_summary': {
                'total_subproblems': len(problem_data['subproblems']),
                'trivial_count': 0,
                'avg_difficulty': 0,
                'is_problematic': False
            }
        }
        
        # Analyze main problem
        if problem_data['main']:
            try:
                with open(problem_data['main'], 'r', encoding='utf-8') as f:
                    main_content = f.read()
                
                result['main_problem'] = {
                    'file': str(problem_data['main']),
                    'content_length': len(main_content)
                }
            except Exception as e:
                print(f"Error reading main problem {problem_data['main']}: {e}")
        
        # Analyze subproblems
        difficulty_scores = []
        
        for sub_data in problem_data['subproblems']:
            try:
                with open(sub_data['file'], 'r', encoding='utf-8') as f:
                    sub_content = f.read()
                
                analysis = self.analyze_subproblem_content(sub_content)
                difficulty_scores.append(analysis['difficulty_score'])
                
                sub_result = {
                    'file': str(sub_data['file']),
                    'filename': sub_data['filename'],
                    'number': sub_data['number'],
                    'analysis': analysis
                }
                
                result['subproblems'].append(sub_result)
                
                # Track trivial subproblems
                if analysis['is_trivial']:
                    result['trivial_subproblems'].append(sub_result)
                
            except Exception as e:
                print(f"Error reading subproblem {sub_data['file']}: {e}")
        
        # Calculate summary
        if difficulty_scores:
            result['analysis_summary']['avg_difficulty'] = sum(difficulty_scores) / len(difficulty_scores)
        
        result['analysis_summary']['trivial_count'] = len(result['trivial_subproblems'])
        
        # Determine if problematic (>= 60% subproblems are trivial)
        if len(result['subproblems']) > 0:
            trivial_ratio = len(result['trivial_subproblems']) / len(result['subproblems'])
            if trivial_ratio >= 0.6:  # 60% or more are trivial
                result['analysis_summary']['is_problematic'] = True
        
        return result

    def scan_all_contests(self) -> Dict:
        """Scan tất cả contests"""
        print("=== SCANNING ALL CONTESTS FOR TRIVIAL SUBPROBLEMS ===\n")
        
        all_results = {
            'total_contests': 0,
            'contests_with_problems': 0,
            'problematic_contests': [],
            'all_analyses': [],
            'summary_stats': {
                'total_problem_groups': 0,
                'problematic_groups': 0,
                'total_subproblems': 0,
                'trivial_subproblems': 0
            }
        }
        
        # Scan từng contest directory
        for contest_dir in sorted(self.output_md_dir.iterdir()):
            if not contest_dir.is_dir() or contest_dir.name.startswith('.'):
                continue
            
            all_results['total_contests'] += 1
            print(f"Scanning: {contest_dir.name}")
            
            contest_result = self.scan_contest(contest_dir)
            
            if contest_result['total_problems'] > 0:
                all_results['contests_with_problems'] += 1
                
                # Analyze each problem group in this contest
                contest_analyses = []
                problematic_count = 0
                
                for problem_letter, problem_data in contest_result['problems'].items():
                    analysis = self.analyze_problem_group(
                        contest_result['contest_name'], 
                        problem_letter, 
                        problem_data
                    )
                    
                    contest_analyses.append(analysis)
                    all_results['all_analyses'].append(analysis)
                    
                    # Update summary stats
                    all_results['summary_stats']['total_problem_groups'] += 1
                    all_results['summary_stats']['total_subproblems'] += analysis['analysis_summary']['total_subproblems']
                    all_results['summary_stats']['trivial_subproblems'] += analysis['analysis_summary']['trivial_count']
                    
                    if analysis['analysis_summary']['is_problematic']:
                        problematic_count += 1
                        all_results['summary_stats']['problematic_groups'] += 1
                
                # Check if contest is problematic (>= 50% of problems are problematic)
                if contest_result['total_problems'] > 0:
                    problematic_ratio = problematic_count / contest_result['total_problems']
                    if problematic_ratio >= 0.5:
                        all_results['problematic_contests'].append({
                            'contest_name': contest_result['contest_name'],
                            'total_problems': contest_result['total_problems'],
                            'problematic_problems': problematic_count,
                            'problematic_ratio': problematic_ratio,
                            'analyses': contest_analyses
                        })
        
        return all_results

    def print_detailed_report(self, results: Dict):
        """In báo cáo chi tiết"""
        print("\n" + "="*80)
        print("DETAILED SUBPROBLEM DIFFICULTY ANALYSIS REPORT")
        print("="*80)
        
        # Summary statistics
        stats = results['summary_stats']
        print("\n📊 OVERALL STATISTICS:")
        print(f"Total contests scanned: {results['total_contests']}")
        print(f"Contests with problems: {results['contests_with_problems']}")
        print(f"Total problem groups: {stats['total_problem_groups']}")
        print(f"Total subproblems: {stats['total_subproblems']}")
        print(f"Trivial subproblems: {stats['trivial_subproblems']}")
        
        if stats['total_subproblems'] > 0:
            trivial_percentage = (stats['trivial_subproblems'] / stats['total_subproblems']) * 100
            print(f"Trivial percentage: {trivial_percentage:.1f}%")
        
        print(f"Problematic contests: {len(results['problematic_contests'])}")
        
        # List problematic contests
        if results['problematic_contests']:
            print(f"\n🚨 PROBLEMATIC CONTESTS ({len(results['problematic_contests'])}):")
            print("-" * 60)
            
            for contest in results['problematic_contests']:
                print(f"\n❌ {contest['contest_name']}")
                print(f"   Problems: {contest['total_problems']}, Problematic: {contest['problematic_problems']} ({contest['problematic_ratio']*100:.1f}%)")
                
                # Show problematic problems in this contest
                for analysis in contest['analyses']:
                    if analysis['analysis_summary']['is_problematic']:
                        trivial_count = analysis['analysis_summary']['trivial_count']
                        total_count = analysis['analysis_summary']['total_subproblems']
                        avg_diff = analysis['analysis_summary']['avg_difficulty']
                        
                        print(f"     🔴 Problem {analysis['problem']}: {trivial_count}/{total_count} trivial subproblems (avg difficulty: {avg_diff:.1f})")
                        
                        # List trivial subproblems
                        for trivial_sub in analysis['trivial_subproblems']:
                            filename = trivial_sub['filename']
                            score = trivial_sub['analysis']['difficulty_score']
                            reasons = trivial_sub['analysis']['trivial_reasons'][:2]  # Show top 2 reasons
                            print(f"       - {filename}: {score:.1f} ({', '.join(reasons)})")
        
        # Show some good examples
        good_contests = []
        for contest_data in results['problematic_contests']:
            # Find contests that are NOT in problematic list
            pass
        
        # Find contests with low trivial rates
        contest_trivial_rates = {}
        for analysis in results['all_analyses']:
            contest = analysis['contest']
            if contest not in contest_trivial_rates:
                contest_trivial_rates[contest] = {'trivial': 0, 'total': 0}
            
            contest_trivial_rates[contest]['trivial'] += analysis['analysis_summary']['trivial_count']
            contest_trivial_rates[contest]['total'] += analysis['analysis_summary']['total_subproblems']
        
        good_contests = []
        for contest, data in contest_trivial_rates.items():
            if data['total'] > 0:
                rate = data['trivial'] / data['total']
                if rate < 0.3:  # Less than 30% trivial
                    good_contests.append((contest, rate, data))
        
        if good_contests:
            print("\n✅ GOOD CONTESTS (low trivial rate):")
            print("-" * 60)
            good_contests.sort(key=lambda x: x[1])  # Sort by trivial rate
            
            for contest, rate, data in good_contests[:10]:  # Show top 10
                print(f"✓ {contest}: {rate*100:.1f}% trivial ({data['trivial']}/{data['total']} subproblems)")

    def save_report(self, results: Dict):
        """Lưu báo cáo ra file"""
        report_file = self.base_dir / "trivial_subproblems_report.json"
        
        try:
            with open(report_file, 'w', encoding='utf-8') as f:
                json.dump(results, f, ensure_ascii=False, indent=2, default=str)
            print(f"\n📝 Detailed report saved to: {report_file}")
        except Exception as e:
            print(f"Error saving report: {e}")

def main():
    scanner = SubproblemDifficultyScanner()
    
    print("Starting comprehensive subproblem difficulty scan...")
    print(f"Scanning directory: {scanner.output_md_dir}")
    
    # Run the scan
    results = scanner.scan_all_contests()
    
    # Print detailed report
    scanner.print_detailed_report(results)
    
    # Save detailed report
    scanner.save_report(results)
    
    print("\n✅ Scan completed!")

if __name__ == "__main__":
    main()