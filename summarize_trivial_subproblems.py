#!/usr/bin/env python3
"""
Tóm tắt các subproblems quá dễ từ báo cáo JSON
"""

import json
from pathlib import Path

def summarize_trivial_subproblems():
    """Tóm tắt các subproblems quá dễ"""
    
    report_file = Path("d:\\ICPC_markdown\\trivial_subproblems_report.json")
    
    if not report_file.exists():
        print("Báo cáo JSON không tồn tại!")
        return
    
    with open(report_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print("="*80)
    print("🔍 TÓM TẮT CÁC SUBPROBLEMS QUÁ DỄ")
    print("="*80)
    
    # Overall stats
    total_subproblems = data['summary_stats']['total_subproblems']
    trivial_subproblems = data['summary_stats']['trivial_subproblems']
    trivial_percentage = (trivial_subproblems / total_subproblems) * 100 if total_subproblems > 0 else 0
    
    print(f"\n📊 TỔNG QUAN:")
    print(f"   • Tổng số contests: {data['total_contests']}")
    print(f"   • Tổng số subproblems: {total_subproblems}")
    print(f"   • Subproblems quá dễ: {trivial_subproblems} ({trivial_percentage:.1f}%)")
    print(f"   • Contests có vấn đề: {len(data['problematic_contests'])}")
    
    # Count trivial patterns
    pattern_counts = {}
    trivial_by_contest = {}
    
    for analysis in data['all_analyses']:
        contest = analysis['contest']
        if contest not in trivial_by_contest:
            trivial_by_contest[contest] = []
        
        for sub in analysis['trivial_subproblems']:
            trivial_by_contest[contest].append(sub)
            
            # Count patterns
            for reason in sub['analysis']['trivial_reasons']:
                if reason not in pattern_counts:
                    pattern_counts[reason] = 0
                pattern_counts[reason] += 1
    
    # Most common trivial patterns
    print(f"\n🏷️  CÁC PATTERN TRIVIAL PHỔ BIẾN NHẤT:")
    sorted_patterns = sorted(pattern_counts.items(), key=lambda x: x[1], reverse=True)
    for pattern, count in sorted_patterns[:10]:
        print(f"   • {pattern}: {count} lần")
    
    # Contests with most trivial subproblems
    print(f"\n🚨 TOP CONTESTS CÓ NHIỀU SUBPROBLEMS QUÁ DỄ NHẤT:")
    contest_trivial_counts = [(contest, len(subs)) for contest, subs in trivial_by_contest.items()]
    contest_trivial_counts.sort(key=lambda x: x[1], reverse=True)
    
    for i, (contest, count) in enumerate(contest_trivial_counts[:15]):
        if count > 0:
            print(f"   {i+1:2d}. {contest}: {count} subproblems")
    
    # Examples of most trivial subproblems
    print(f"\n💀 VÍ DỤ CÁC SUBPROBLEMS QUÁ DỄ ĐIỂN HÌNH:")
    
    most_trivial = []
    for analysis in data['all_analyses']:
        for sub in analysis['trivial_subproblems']:
            score = sub['analysis']['difficulty_score']
            most_trivial.append((
                f"{analysis['contest']} - {analysis['problem']}_{sub['number']}",
                score,
                sub['analysis']['trivial_reasons'][:3]  # Top 3 reasons
            ))
    
    most_trivial.sort(key=lambda x: x[1])  # Sort by difficulty score
    
    for i, (name, score, reasons) in enumerate(most_trivial[:20]):
        print(f"   {i+1:2d}. {name}")
        print(f"       Score: {score:.1f}, Reasons: {', '.join(reasons)}")
    
    # Good contests (low trivial rate)
    print(f"\n✅ CONTESTS TỐT (ÍT SUBPROBLEMS TRIVIAL):")
    
    contest_stats = {}
    for analysis in data['all_analyses']:
        contest = analysis['contest']
        if contest not in contest_stats:
            contest_stats[contest] = {'trivial': 0, 'total': 0}
        
        contest_stats[contest]['trivial'] += analysis['analysis_summary']['trivial_count']
        contest_stats[contest]['total'] += analysis['analysis_summary']['total_subproblems']
    
    good_contests = []
    for contest, stats in contest_stats.items():
        if stats['total'] > 0:
            trivial_rate = stats['trivial'] / stats['total']
            good_contests.append((contest, trivial_rate, stats['trivial'], stats['total']))
    
    good_contests.sort(key=lambda x: x[1])  # Sort by trivial rate
    
    for i, (contest, rate, trivial, total) in enumerate(good_contests[:15]):
        print(f"   {i+1:2d}. {contest}")
        print(f"       Tỷ lệ trivial: {rate*100:.1f}% ({trivial}/{total})")
    
    # Regional vs World Finals comparison
    print(f"\n🏆 SO SÁNH REGIONAL VS WORLD FINALS:")
    
    regional_stats = {'trivial': 0, 'total': 0}
    finals_stats = {'trivial': 0, 'total': 0}
    
    for contest, stats in contest_stats.items():
        if 'World Finals' in contest:
            finals_stats['trivial'] += stats['trivial']
            finals_stats['total'] += stats['total']
        else:
            regional_stats['trivial'] += stats['trivial']
            regional_stats['total'] += stats['total']
    
    if regional_stats['total'] > 0:
        regional_rate = regional_stats['trivial'] / regional_stats['total']
        print(f"   • Regional Contests: {regional_rate*100:.1f}% trivial ({regional_stats['trivial']}/{regional_stats['total']})")
    
    if finals_stats['total'] > 0:
        finals_rate = finals_stats['trivial'] / finals_stats['total']
        print(f"   • World Finals: {finals_rate*100:.1f}% trivial ({finals_stats['trivial']}/{finals_stats['total']})")
    
    print(f"\n✅ PHÂN TÍCH HOÀN TẤT!")

if __name__ == "__main__":
    summarize_trivial_subproblems()