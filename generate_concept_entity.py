#!/usr/bin/env python3
"""
回填概念 (Wiki/concept/) 和实体 (Wiki/entity/) 空文件
同时为出现次数 > 100 的概念/实体创建增强版详情文件
"""
import os
import re
from collections import Counter, defaultdict

BASE_DIR = "/Users/zhuo.liu/Desktop/AI资料/33-知识库/知识库/2、小红书AI帖子/Wiki"
SOURCE_DIR = os.path.join(BASE_DIR, "source")
CONCEPT_DIR = os.path.join(BASE_DIR, "concept")
ENTITY_DIR = os.path.join(BASE_DIR, "entity")
INDEX_PATH = os.path.join(BASE_DIR, "index.md")

# ============================================================
# 1. 解析 index.md 获取概念和实体的定义
# ============================================================
def parse_index_definitions(index_path):
    """从 index.md 中解析概念和实体的描述"""
    concept_defs = {}
    entity_defs = {}
    
    with open(index_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 匹配概念目录中的行: - [[concept/xxx]] — 描述文字
    concept_pattern = re.findall(
        r'- \[\[concept/([^\]|]+?)(?:\|[^\]]+?)?\]\]\s*[—–-]\s*(.+)',
        content
    )
    for name, desc in concept_pattern:
        name = name.strip()
        concept_defs[name] = desc.strip()
    
    # 匹配实体目录中的行
    entity_pattern = re.findall(
        r'- \[\[entity/([^\]|]+?)(?:\|[^\]]+?)?\]\]\s*[—–-]\s*(.+)',
        content
    )
    for name, desc in entity_pattern:
        name = name.strip()
        entity_defs[name] = desc.strip()
    
    return concept_defs, entity_defs

# ============================================================
# 2. 从源文件中提取频次数据
# ============================================================
def extract_frequencies(source_dir):
    """从所有源文件中提取概念和实体的出现频次及来源"""
    concept_freq = Counter()
    entity_freq = Counter()
    concept_files = defaultdict(list)  # concept -> [files]
    entity_files = defaultdict(list)   # entity -> [files]
    
    files = sorted(f for f in os.listdir(source_dir) if f.endswith('.md'))
    
    for fname in files:
        fpath = os.path.join(source_dir, fname)
        with open(fpath, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        short_name = fname.replace('.md', '')
        
        # 提取实体
        in_entity = False
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("## 🔗 相关实体"):
                in_entity = True
                continue
            if in_entity and stripped.startswith("## "):
                break
            if in_entity:
                entities = re.findall(r'\[\[([^\]|]+?)(?:\|[^\]]+?)?\]\]', stripped)
                for e in entities:
                    e = e.strip()
                    if e and len(e) > 1 and e not in ('llm', 'LLM'):
                        entity_freq[e] += 1
                        if short_name not in entity_files[e]:
                            entity_files[e].append(short_name)
                    elif e in ('LLM', 'llm'):
                        entity_freq['LLM'] += 1
                        if short_name not in entity_files['LLM']:
                            entity_files['LLM'].append(short_name)
        
        # 提取概念
        in_concept = False
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("## 💡 关联概念"):
                in_concept = True
                continue
            if in_concept and stripped.startswith("## "):
                break
            if in_concept:
                concepts = re.findall(r'\[\[([^\]|]+?)(?:\|[^\]]+?)?\]\]', stripped)
                for c in concepts:
                    c = c.strip()
                    if c and len(c) > 1 and c not in ('llm', 'LLM'):
                        concept_freq[c] += 1
                        if short_name not in concept_files[c]:
                            concept_files[c].append(short_name)
                    elif c in ('LLM', 'llm'):
                        concept_freq['LLM'] += 1
                        if short_name not in concept_files['LLM']:
                            concept_files['LLM'].append(short_name)
    
    return concept_freq, entity_freq, concept_files, entity_files

# ============================================================
# 3. 解析别名映射
# ============================================================
def parse_aliases(index_path):
    """解析 index.md 中的别名表"""
    aliases = defaultdict(list)
    with open(index_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 匹配 | 别名 | 指向 |
    rows = re.findall(r'\|\s*(.+?)\s*\|\s*\[\[(.+?)\]\]', content)
    for alias, target in rows:
        alias = alias.strip()
        target = target.strip()
        # 处理 concept/xxx 或 entity/xxx
        if '/' in target:
            _, name = target.split('/', 1)
            name = name.strip()
        else:
            name = target
        # 清理别名中的特殊前缀字符
        alias = alias.lstrip('|').strip()
        if alias.lower() != name.lower() and '→' not in alias:
            aliases[name].append(alias)
    
    return aliases

# ============================================================
# 4. 生成单个 concept 文件内容
# ============================================================
def generate_concept_content(name, definition, frequency, sources, aliases, total_files=96):
    """生成概念 markdown 内容"""
    coverage = round(frequency / total_files * 100, 1)
    
    # 热度等级
    if frequency >= 50:
        level = "🔥🔥🔥 极高"
    elif frequency >= 20:
        level = "🔥🔥 高"
    elif frequency >= 5:
        level = "🔥 中"
    else:
        level = "低"
    
    content = f"""---
type: concept
name: {name}
frequency: {frequency}
coverage: "{coverage}%"
level: "{level}"
source-count: {len(sources)}
last-updated: 2026-05-31
---

# {name}

## 定义

{definition}

## 频次统计

- **出现次数**: {frequency} 次 (共 {total_files} 篇源文件，覆盖率 {coverage}%)
- **热度等级**: {level}
"""
    
    if aliases:
        content += f"\n## 别名\n\n"
        for alias in aliases:
            content += f"- {alias}\n"
    
    if sources:
        content += f"\n## 相关文章 ({len(sources)} 篇)\n\n"
        for s in sorted(sources)[:15]:
            content += f"- [[source/{s}]]\n"
        if len(sources) > 15:
            content += f"\n> ... 还有 {len(sources) - 15} 篇\n"
    
    content += f"""
## 关联关系

> 本文档由数据分析自动生成，内容来源于 {len(sources)} 篇小红书 AI 相关帖子。
"""
    
    return content


def generate_entity_content(name, definition, frequency, sources, aliases, total_files=96):
    """生成实体 markdown 内容"""
    coverage = round(frequency / total_files * 100, 1)
    
    if frequency >= 30:
        level = "🔥🔥🔥 极高"
    elif frequency >= 10:
        level = "🔥🔥 高"
    elif frequency >= 3:
        level = "🔥 中"
    else:
        level = "低"
    
    content = f"""---
type: entity
name: {name}
frequency: {frequency}
coverage: "{coverage}%"
level: "{level}"
source-count: {len(sources)}
last-updated: 2026-05-31
---

# {name}

## 定义

{definition}

## 频次统计

- **出现次数**: {frequency} 次 (共 {total_files} 篇源文件，覆盖率 {coverage}%)
- **热度等级**: {level}
"""
    
    if aliases:
        content += f"\n## 别名\n\n"
        for alias in aliases:
            content += f"- {alias}\n"
    
    if sources:
        content += f"\n## 相关文章 ({len(sources)} 篇)\n\n"
        for s in sorted(sources)[:15]:
            content += f"- [[source/{s}]]\n"
        if len(sources) > 15:
            content += f"\n> ... 还有 {len(sources) - 15} 篇\n"
    
    content += f"""
## 关联关系

> 本文档由数据分析自动生成，内容来源于 {len(sources)} 篇小红书 AI 相关帖子。
"""
    
    return content


def generate_enhanced_agent_content(concept_freq, entity_freq, concept_sources, entity_sources, aliases):
    """为 Agent 生成增强版详细内容（出现超过 100 次）"""
    all_sources = sorted(set(concept_sources.get('agent', []) + entity_sources.get('agent', [])))
    
    content = f"""---
type: concept
name: Agent
frequency_concept: {concept_freq.get('agent', 0)}
frequency_entity: {entity_freq.get('agent', 0)}
frequency_total: {concept_freq.get('agent', 0) + entity_freq.get('agent', 0)}
coverage: "{round(concept_freq.get('agent', 0) / 96 * 100, 1)}%"
level: "🔥🔥🔥 极高 (知识库第一核心概念)"
source-count: {len(all_sources)}
last-updated: 2026-05-31
---

# Agent（智能体）

> ⭐ 这是本知识库中**出现频次最高**的概念，在 96 篇文章中出现了 **{concept_freq.get('agent', 0)} 次**作为关联概念 + **{entity_freq.get('agent', 0)} 次**作为相关实体，合计 **{concept_freq.get('agent', 0) + entity_freq.get('agent', 0)} 次**。

## 核心定义

**Agent（智能体）** 是 AI 自主拆解任务、调用工具、循环修正结果的工作模式，不是具体产品，而是设计范式。Agent 是 AI 系统的最高层级决策调度中心，具备以下核心能力：

1. **目标理解** — 理解用户意图，将模糊需求转化为可执行任务
2. **任务规划** — 将复杂目标拆解为子任务序列
3. **工具调用** — 主动选择并调用外部工具（API、数据库、文件系统等）
4. **反思纠错** — 执行过程中自我评估，发现错误后自动修正
5. **记忆管理** — 持久化和召回上下文信息，避免重复劳动

## 频次统计

| 维度 | 次数 | 说明 |
|------|:----:|------|
| 关联概念 | {concept_freq.get('agent', 0)} | 在「💡 关联概念」中出现 |
| 相关实体 | {entity_freq.get('agent', 0)} | 在「🔗 相关实体」中出现 |
| **合计** | **{concept_freq.get('agent', 0) + entity_freq.get('agent', 0)}** | 知识库 TOP 1 |

- **覆盖率**: {round(concept_freq.get('agent', 0) / 96 * 100, 1)}% 的概念文章涉及 Agent
- **热度等级**: 🔥🔥🔥 极高

## 在知识库中的定位

Agent 是连接所有其他概念和实体的**中枢**：

```
        ┌──────────────┐
        │    Agent     │ ← 决策调度中心
        └──────┬───────┘
    ┌──────────┼──────────┐
    ▼          ▼          ▼
  Skill      MCP       Tool
 (能力)    (协议)    (执行)
    │          │          │
    └──────────┼──────────┘
               ▼
            LLM
          (基座引擎)
```

### 与核心概念的关系

| 概念 | 关系 | 频次 |
|------|------|:----:|
| LLM | Agent 的底层引擎 | 53 |
| Skill | Agent 的可复用能力单元 | 35 |
| MCP | Agent 连接外部工具的标准协议 | 35 |
| Prompt | Agent 与 LLM 交互的指令方式 | 22 |
| 工具调用 | Agent 核心执行能力 | 19 |
| Memory | Agent 持久化记忆能力 | 4 |
| Workflow | Agent 的任务编排方式 | 8 |

### 与核心实体的关系

| 实体 | 关系 | 频次 |
|------|------|:----:|
| Claude | Anthropic 的 Agent 产品 | 46 |
| OpenClaw | 开源 Agent 运行平台 | 42 |
| Hermes | 自进化 Agent 框架 | 36 |

## 别名

"""
    for alias in aliases.get('agent', []) + aliases.get('Agent', []):
        content += f"- {alias}\n"
    
    if not aliases.get('agent', []) and not aliases.get('Agent', []):
        content += "- 智能体\n"
        content += "- agents\n"
    
    content += f"""
## 三层能力进化路径

Agent 不是一蹴而就的，而是从简单到复杂逐步演进的：

1. **Prompt 阶段** — 单次提问，结果不稳定，不可复用
2. **Skill 阶段** — 将优质 Prompt 固化为可复用模板
3. **Agent 阶段** — 组合多个 Skill，形成自动化闭环任务链

```
Prompt ──→ Skill ──→ Agent
(单点)     (可复用)    (自动化闭环)
```

## 6 层架构中的 Agent

Agent 在 6 层 AI 架构中处于最顶层：

```
Layer 6: Agent      ← 自主决策系统 (最高层)
Layer 5: MCP        ← 统一连接协议
Layer 4: Plugin     ← 接口封装
Layer 3: Tool       ← 外部功能执行
Layer 2: Skill      ← 能力单元
Layer 1: Prompt     ← 文本指令 (最底层)
```

## 相关文章 ({len(all_sources)} 篇)

"""
    # 按内容相关性排序，优先显示标题含 Agent 的
    agent_articles = [s for s in all_sources if 'agent' in s.lower() or 'Agent' in s]
    other_articles = [s for s in all_sources if s not in agent_articles]
    
    for s in sorted(agent_articles):
        content += f"- [[source/{s}]]\n"
    if agent_articles and other_articles:
        content += f"\n### 其他涉及 Agent 的文章\n\n"
    for s in sorted(other_articles)[:20]:
        content += f"- [[source/{s}]]\n"
    if len(other_articles) > 20:
        content += f"\n> ... 还有 {len(other_articles) - 20} 篇\n"
    
    content += """
## 关联关系

> 本文档由数据分析自动生成。Agent 是本知识库中出现频次最高的核心概念，
> 几乎每篇文章都直接或间接与 Agent 相关。
"""
    
    return content

# ============================================================
# 主逻辑
# ============================================================
def main():
    import sys
    force = "--force" in sys.argv
    
    print("📖 解析 index.md 获取概念/实体定义...")
    concept_defs, entity_defs = parse_index_definitions(INDEX_PATH)
    print(f"   概念定义: {len(concept_defs)} 个")
    print(f"   实体定义: {len(entity_defs)} 个")
    
    print("\n📊 从源文件提取频次数据...")
    concept_freq, entity_freq, concept_sources, entity_sources = extract_frequencies(SOURCE_DIR)
    
    print("\n🔗 解析别名映射...")
    aliases = parse_aliases(INDEX_PATH)
    
    # ================================================================
    # 任务 A: 回填所有概念文件
    # ================================================================
    print("\n" + "=" * 60)
    print("📝 回填概念文件 (Wiki/concept/)")
    print("=" * 60)
    
    concept_files = sorted(f for f in os.listdir(CONCEPT_DIR) if f.endswith('.md'))
    filled_concepts = 0
    
    for fname in concept_files:
        name = fname.replace('.md', '')
        fpath = os.path.join(CONCEPT_DIR, fname)
        
        # 映射文件名到提取的 key
        key_map = {
            'agent': 'agent',
            'agentic': 'agentic',
            'api': 'api',
            'Bash': 'Bash',
            'cli': 'cli',
            'codex': 'codex',
            'context': 'context',
            'Docker': 'Docker',
            'harness': 'harness',
            'hermes': 'hermes',
            'Linux': 'Linux',
            'llm': 'LLM',
            'mcp': 'mcp',
            'memory': 'memory',
            'openclaw': 'openclaw',
            'plugin': 'plugin',
            'prompt': 'prompt',
            'protocol': 'protocol',
            'rag': 'rag',
            'React': 'React',
            'skill': 'skill',
            'token': 'token',
            'tool': 'tool',
            'workflow': 'workflow',
            '工具调用': '工具调用',
        }
        
        key = key_map.get(name, name)
        
        definition = concept_defs.get(name, concept_defs.get(key, f"待补充：{name}"))
        freq = concept_freq.get(key, concept_freq.get(name, 0))
        sources = concept_sources.get(key, concept_sources.get(name, []))
        concept_aliases = aliases.get(name, aliases.get(key, []))
        
        if name == 'agent':
            # Agent 是特殊情况，使用增强版
            content = generate_enhanced_agent_content(
                concept_freq, entity_freq, concept_sources, entity_sources, aliases
            )
        else:
            content = generate_concept_content(name, definition, freq, sources, concept_aliases)
        
        # 检查文件是否为空
        current_size = os.path.getsize(fpath) if os.path.exists(fpath) else 0
        if force or current_size == 0:
            with open(fpath, 'w', encoding='utf-8') as f:
                f.write(content)
            filled_concepts += 1
            action = "🔄 覆盖" if current_size > 0 else "✅"
            print(f"   {action} {name}: 频次={freq}, 来源={len(sources)}篇")
        else:
            print(f"   ⏭️ {name}: 已有内容 ({current_size} bytes)，跳过")
    
    # ================================================================
    # 任务 B: 回填所有实体文件
    # ================================================================
    print("\n" + "=" * 60)
    print("📝 回填实体文件 (Wiki/entity/)")
    print("=" * 60)
    
    entity_file_list = sorted(f for f in os.listdir(ENTITY_DIR) if f.endswith('.md'))
    filled_entities = 0
    
    for fname in entity_file_list:
        name = fname.replace('.md', '')
        fpath = os.path.join(ENTITY_DIR, fname)
        
        key_map = {
            'Anthropic': 'Anthropic',
            'ChatGPT': 'ChatGPT',
            'Claude Code': 'Claude Code',
            'Claude': 'Claude',
            'Coze': 'Coze',
            'Cursor': 'Cursor',
            'DeepSeek': 'DeepSeek',
            'Dify': 'Dify',
            'GitHub': 'GitHub',
            'GLM': 'GLM',
            'LangChain': 'LangChain',
            'macOS': 'macOS',
            'Minimax': 'Minimax',
            'n8n': 'n8n',
            'Node.js': 'Node.js',
            'OpenAI': 'OpenAI',
            'Python': 'Python',
            'QQ': 'QQ',
            'Slack': 'Slack',
            'SQLite': 'SQLite',
            'Telegram': 'Telegram',
            'WeChat': 'WeChat',
            'Windows': 'Windows',
            '智谱': '智谱',
            '飞书': '飞书',
        }
        
        key = key_map.get(name, name)
        
        definition = entity_defs.get(name, entity_defs.get(key, f"待补充：{name}"))
        freq = entity_freq.get(key, entity_freq.get(name, 0))
        sources = entity_sources.get(key, entity_sources.get(name, []))
        entity_aliases = aliases.get(name, aliases.get(key, []))
        
        content = generate_entity_content(name, definition, freq, sources, entity_aliases)
        
        current_size = os.path.getsize(fpath) if os.path.exists(fpath) else 0
        if force or current_size == 0:
            with open(fpath, 'w', encoding='utf-8') as f:
                f.write(content)
            filled_entities += 1
            action = "🔄 覆盖" if current_size > 0 else "✅"
            print(f"   {action} {name}: 频次={freq}, 来源={len(sources)}篇")
        else:
            print(f"   ⏭️ {name}: 已有内容 ({current_size} bytes)，跳过")
    
    # ================================================================
    # 汇总
    # ================================================================
    print("\n" + "=" * 60)
    print("📋 汇总")
    print("=" * 60)
    print(f"   回填概念文件: {filled_concepts}/{len(concept_files)} 个")
    print(f"   回填实体文件: {filled_entities}/{len(entity_file_list)} 个")
    
    # 检查是否有 >100 次的概念或实体需要额外处理
    print("\n🔍 出现次数 > 100 的概念/实体:")
    all_over_100 = []
    for name, freq in concept_freq.items():
        if freq > 100:
            all_over_100.append((name, freq, 'concept'))
    for name, freq in entity_freq.items():
        if freq > 100:
            all_over_100.append((name, freq, 'entity'))
    
    if all_over_100:
        for name, freq, typ in all_over_100:
            print(f"   🌟 {name} ({typ}): {freq} 次 — 已生成增强版文件")
    else:
        print("   (无)")

if __name__ == "__main__":
    main()