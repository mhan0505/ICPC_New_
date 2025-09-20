#!/usr/bin/env python3
"""
Liệt kê chi tiết tất cả subproblems quá dễ
"""

import json
from pathlib import Path

def list_all_trivial_subproblems():
    """Liệt kê tất cả subproblems quá dễ theo contest"""
    
    report_file = Path("d:\\ICPC_markdown\\trivial_subproblems_report.json")
    
    if not report_file.exists():
        print("Báo cáo JSON không tồn tại!")
        return
    
    with open(report_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print("="*100)
    print("📋 DANH SÁCH CHI TIẾT TẤT CẢ SUBPROBLEMS QUÁ DỄ")
    print("="*100)
    
    # Group trivial subproblems by contest
    trivial_by_contest = {}
    
    for analysis in data['all_analyses']:
        contest = analysis['contest']
        problem = analysis['problem']
        
        if analysis['trivial_subproblems']:  # Nếu có subproblems trivial
            if contest not in trivial_by_contest:
                trivial_by_contest[contest] = {}
            
            trivial_by_contest[contest][problem] = analysis['trivial_subproblems']
    
    # Sort contests by number of trivial subproblems (descending)
    contest_counts = [(contest, sum(len(probs[prob]) for prob in probs)) 
                     for contest, probs in trivial_by_contest.items()]
    contest_counts.sort(key=lambda x: x[1], reverse=True)
    
    total_trivial = sum(count for _, count in contest_counts)
    
    print(f"\n🔢 TỔNG SỐ: {total_trivial} subproblems quá dễ trong {len(contest_counts)} contests")
    print("-" * 100)
    
    for rank, (contest, total_count) in enumerate(contest_counts, 1):
        problems = trivial_by_contest[contest]
        
        print(f"\n{rank:2d}. 🏟️  {contest}")
        print(f"    📊 Tổng: {total_count} subproblems quá dễ trong {len(problems)} problems")
        
        # Sort problems by letter
        sorted_problems = sorted(problems.items())
        
        for problem_letter, trivial_subs in sorted_problems:
            print(f"    \n    🔤 Problem {problem_letter}: {len(trivial_subs)} subproblems quá dễ")
            
            # Sort subproblems by number
            trivial_subs.sort(key=lambda x: x['number'])
            
            for sub in trivial_subs:
                score = sub['analysis']['difficulty_score']
                reasons = sub['analysis']['trivial_reasons']
                
                print(f"      • {sub['filename']}")
                print(f"        Độ khó: {score:.1f}/100")
                print(f"        Lý do: {', '.join(reasons[:3])}")  # Show top 3 reasons
                
                if len(reasons) > 3:
                    print(f"        (và {len(reasons)-3} lý do khác...)")
    
    # Statistics by year
    print(f"\n\n📅 THỐNG KÊ THEO NĂM:")
    print("-" * 50)
    
    year_stats = {}
    for contest, count in contest_counts:
        # Extract year from contest name
        year_match = None
        for word in contest.split():
            if word.isdigit() and len(word) == 4 and word.startswith('20'):
                year_match = word
                break
        
        if year_match:
            year = year_match
            if year not in year_stats:
                year_stats[year] = {'contests': 0, 'trivial_count': 0}
            year_stats[year]['contests'] += 1
            year_stats[year]['trivial_count'] += count
    
    for year in sorted(year_stats.keys()):
        stats = year_stats[year]
        avg_per_contest = stats['trivial_count'] / stats['contests'] if stats['contests'] > 0 else 0
        print(f"   {year}: {stats['trivial_count']} trivial subproblems trong {stats['contests']} contests (TB: {avg_per_contest:.1f}/contest)")
    
    # Most problematic patterns
    print(f"\n\n🔍 CÁC PATTERN QUÁ DỄ PHỔ BIẾN:")
    print("-" * 50)
    
    pattern_examples = {}
    for analysis in data['all_analyses']:
        for sub in analysis['trivial_subproblems']:
            for reason in sub['analysis']['trivial_reasons']:
                if reason not in pattern_examples:
                    pattern_examples[reason] = []
                
                example = f"{analysis['contest']} - {analysis['problem']}_{sub['number']}"
                if example not in pattern_examples[reason]:
                    pattern_examples[reason].append(example)
    
    # Sort by frequency
    pattern_counts = [(pattern, len(examples)) for pattern, examples in pattern_examples.items()]
    pattern_counts.sort(key=lambda x: x[1], reverse=True)
    
    for pattern, count in pattern_counts[:15]:
        print(f"   • {pattern}: {count} lần")
        # Show a few examples
        examples = pattern_examples[pattern][:3]
        for example in examples:
            print(f"     - {example}")
        if len(pattern_examples[pattern]) > 3:
            print(f"     - (và {len(pattern_examples[pattern])-3} ví dụ khác...)")
    
    print(f"\n✅ HOÀN TẤT! Đã liệt kê {total_trivial} subproblems quá dễ.")

if __name__ == "__main__":
    list_all_trivial_subproblems()