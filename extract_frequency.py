#!/usr/bin/env python3
"""
从小红书AI帖子 Wiki/source 目录中提取高频核心概念和实体
"""
import os
import re
from collections import Counter

SOURCE_DIR = "/Users/zhuo.liu/Desktop/AI资料/33-知识库/知识库/2、小红书AI帖子/Wiki/source"

def extract_section(lines, start_marker, end_markers=None):
    """提取某个section下的所有内容，直到遇到下一个##或文件结束"""
    if end_markers is None:
        end_markers = ["## ", "---"]
    
    in_section = False
    content = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith(start_marker):
            in_section = True
            continue
        if in_section:
            # 遇到下一个 section 或分隔符则停止
            if any(stripped.startswith(m) for m in end_markers if m != start_marker):
                break
            if stripped:
                content.append(stripped)
    return content

def parse_wiki_links(text):
    """提取 [[xxx]] 中的内容，支持 [[xxx]] 和 [[xxx|yyy]] 格式"""
    links = re.findall(r'\[\[([^\]|]+?)(?:\|[^\]]+?)?\]\]', text)
    # 清理：去除末尾的括号残留
    cleaned = []
    for link in links:
        link = link.strip()
        # 过滤掉明显不是概念/实体的内容（如纯数字、文件名等）
        if link and len(link) > 1:
            cleaned.append(link)
    return cleaned

def extract_hashtags(text):
    """提取 #xxx 格式的标签"""
    tags = re.findall(r'#([^\s#]+)', text)
    return [t.strip() for t in tags if t.strip()]

def normalize_term(term):
    """规范化术语：统一大小写、去除多余空格"""
    term = term.strip()
    # 常见别名统一
    alias_map = {
        "llm（llm）": "LLM",
        "llm(llm)": "LLM",
        "agent（agent）": "Agent",
        "ai agent": "Agent",
        "AI Agent": "Agent",
        "ai agent": "Agent",
        "aiagent": "Agent",
        "ai [[agent]]": "Agent",
        "mcp（mcp）": "MCP",
    }
    for k, v in alias_map.items():
        if term.lower() == k.lower():
            return v
    # 统一首字母大写（英文）
    if term.isascii() and not term[0].isupper():
        # 可能是专有名词，不做强制转换
        pass
    return term

def main():
    all_entities = Counter()
    all_concepts = Counter()
    all_tags = Counter()
    file_entity_map = {}  # entity -> [files]
    file_concept_map = {}  # concept -> [files]
    
    files = sorted(f for f in os.listdir(SOURCE_DIR) if f.endswith('.md') and f != '.DS_Store')
    
    for fname in files:
        fpath = os.path.join(SOURCE_DIR, fname)
        with open(fpath, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # 提取相关实体
        entity_lines = extract_section(lines, "## 🔗 相关实体")
        for line in entity_lines:
            entities = parse_wiki_links(line)
            for e in entities:
                e_norm = normalize_term(e)
                all_entities[e_norm] += 1
                if e_norm not in file_entity_map:
                    file_entity_map[e_norm] = []
                file_entity_map[e_norm].append(fname.replace('.md', ''))
        
        # 提取关联概念
        concept_lines = extract_section(lines, "## 💡 关联概念")
        for line in concept_lines:
            concepts = parse_wiki_links(line)
            for c in concepts:
                c_norm = normalize_term(c)
                all_concepts[c_norm] += 1
                if c_norm not in file_concept_map:
                    file_concept_map[c_norm] = []
                file_concept_map[c_norm].append(fname.replace('.md', ''))
        
        # 提取关键词标签
        tag_lines = extract_section(lines, "## 🏷️ 关键词标签")
        for line in tag_lines:
            tags = extract_hashtags(line)
            for t in tags:
                # 清理 [[xxx]] 残留
                t_clean = t.replace('[[', '').replace(']]', '')
                all_tags[t_clean] += 1
    
    # ===== 输出结果 =====
    print("=" * 80)
    print("📊 小红书AI帖子知识库 - 高频核心概念与实体分析")
    print(f"   共分析 {len(files)} 个源文件")
    print("=" * 80)
    
    # 高频实体 TOP 30
    print(f"\n{'─' * 80}")
    print("🏢 高频实体 TOP 30 (出现频次 >= 2)")
    print(f"{'─' * 80}")
    print(f"{'排名':<5} {'实体名称':<30} {'频次':<8} {'出现文章数'}")
    print(f"{'─' * 80}")
    
    top_entities = [(k, v) for k, v in all_entities.most_common() if v >= 2]
    for i, (entity, count) in enumerate(top_entities[:30], 1):
        file_count = len(file_entity_map.get(entity, []))
        print(f"{i:<5} {entity:<30} {count:<8} {file_count} 篇")
    
    # 高频概念 TOP 30
    print(f"\n{'─' * 80}")
    print("💡 高频关联概念 TOP 30 (出现频次 >= 2)")
    print(f"{'─' * 80}")
    print(f"{'排名':<5} {'概念名称':<30} {'频次':<8} {'出现文章数'}")
    print(f"{'─' * 80}")
    
    top_concepts = [(k, v) for k, v in all_concepts.most_common() if v >= 2]
    for i, (concept, count) in enumerate(top_concepts[:30], 1):
        file_count = len(file_concept_map.get(concept, []))
        print(f"{i:<5} {concept:<30} {count:<8} {file_count} 篇")
    
    # 高频标签 TOP 20
    print(f"\n{'─' * 80}")
    print("🏷️ 高频关键词标签 TOP 20 (出现频次 >= 3)")
    print(f"{'─' * 80}")
    print(f"{'排名':<5} {'标签名称':<35} {'频次'}")
    print(f"{'─' * 80}")
    
    top_tags = [(k, v) for k, v in all_tags.most_common() if v >= 3]
    for i, (tag, count) in enumerate(top_tags[:20], 1):
        print(f"{i:<5} {tag:<35} {count}")
    
    # 综合分析：实体 + 概念的交叉热度
    print(f"\n{'─' * 80}")
    print("🔥 综合热度 TOP 15 (实体 + 关联概念 合并统计)")
    print(f"{'─' * 80}")
    
    combined = Counter()
    for k, v in all_entities.items():
        combined[k] += v
    for k, v in all_concepts.items():
        combined[k] += v
    
    # 去重合并同类项
    merge_map = {
        'agent': 'Agent',
        'Agent': 'Agent',
        'mcp': 'MCP',
        'MCP': 'MCP',
        'skill': 'Skill',
        'Skill': 'Skill',
        'llm': 'LLM',
        'LLM': 'LLM',
        'openclaw': 'OpenClaw',
        'OpenClaw': 'OpenClaw',
        'hermes': 'Hermes',
        'Hermes': 'Hermes',
        'prompt': 'Prompt',
        'Prompt': 'Prompt',
        'claude': 'Claude',
        'Claude': 'Claude',
        'harness': 'Harness',
        'Harness': 'Harness',
        'codex': 'Codex',
        'Codex': 'Codex',
    }
    merged = Counter()
    for k, v in combined.items():
        key = merge_map.get(k, k)
        merged[key] += v
    
    print(f"{'排名':<5} {'名称':<25} {'总出现频次':<12} {'类型倾向'}")
    print(f"{'─' * 80}")
    for i, (term, count) in enumerate(merged.most_common(15), 1):
        entity_count = all_entities.get(term, 0)
        concept_count = all_concepts.get(term, 0)
        if entity_count > concept_count * 2:
            tendency = "← 偏实体"
        elif concept_count > entity_count * 2:
            tendency = "← 偏概念"
        else:
            tendency = "⇄ 均衡"
        print(f"{i:<5} {term:<25} {count:<12} {tendency}")
    
    # 低频但独特的概念和实体
    print(f"\n{'─' * 80}")
    print("🔍 低频但独特的概念/实体 (仅出现1次但有独立价值)")
    print(f"{'─' * 80}")
    unique_entities = [k for k, v in all_entities.items() if v == 1]
    unique_concepts = [k for k, v in all_concepts.items() if v == 1]
    
    print(f"\n独特实体 ({len(unique_entities)} 个):")
    for e in sorted(unique_entities):
        print(f"  • {e}  → {file_entity_map.get(e, ['?'])[0]}")
    
    print(f"\n独特概念 ({len(unique_concepts)} 个):")
    for c in sorted(unique_concepts):
        print(f"  • {c}  → {file_concept_map.get(c, ['?'])[0]}")

if __name__ == "__main__":
    main()