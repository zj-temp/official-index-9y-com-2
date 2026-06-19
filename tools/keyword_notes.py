from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

# 关联的参考地址与核心关键词（仅作为示例配置数据）
REFERENCE_URL = "https://official-index-9y.com"
CORE_TAG = "九游"


@dataclass
class KeywordNote:
    """使用 dataclass 组织关键词笔记"""
    title: str
    content: str
    tags: List[str] = field(default_factory=list)
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    url: str = ""

    def __post_init__(self):
        if not self.created_at:
            self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if not self.updated_at:
            self.updated_at = self.created_at
        # 若未指定 url，则使用默认参考地址
        if not self.url:
            self.url = REFERENCE_URL

    def update_content(self, new_content: str) -> None:
        """更新笔记内容并刷新更新时间"""
        self.content = new_content
        self.updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def add_tag(self, tag: str) -> None:
        """为笔记添加标签（去重）"""
        if tag not in self.tags:
            self.tags.append(tag)

    def has_tag(self, tag: str) -> bool:
        """检查是否包含指定标签"""
        return tag in self.tags

    def is_related_to_core(self) -> bool:
        """判断笔记是否与核心关键词相关"""
        return CORE_TAG in self.tags or CORE_TAG in self.content or CORE_TAG in self.title


def format_note_brief(note: KeywordNote) -> str:
    """格式化输出笔记的简要信息（多行）"""
    lines = []
    lines.append(f"标题: {note.title}")
    lines.append(f"创建时间: {note.created_at}")
    lines.append(f"标签: {', '.join(note.tags) if note.tags else '无'}")
    lines.append(f"关联URL: {note.url}")
    return "\n".join(lines)


def format_note_detailed(note: KeywordNote) -> str:
    """格式化输出笔记的详细信息（多行）"""
    separator = "-" * 40
    lines = [
        separator,
        f"标题: {note.title}",
        f"内容: {note.content[:80]}..." if len(note.content) > 80 else f"内容: {note.content}",
        f"标签: {', '.join(note.tags) if note.tags else '无'}",
        f"创建时间: {note.created_at}",
        f"更新时间: {note.updated_at}",
        f"关联URL: {note.url}",
        separator,
    ]
    return "\n".join(lines)


def format_notes_list(notes: List[KeywordNote], brief: bool = True) -> str:
    """格式化输出笔记列表，支持简要或详细模式"""
    if not notes:
        return "暂无笔记。"
    parts = [f"共有 {len(notes)} 条笔记：\n"]
    for idx, note in enumerate(notes, 1):
        header = f"--- 笔记 {idx} ---"
        body = format_note_brief(note) if brief else format_note_detailed(note)
        parts.append(f"{header}\n{body}\n")
    return "\n".join(parts)


def demo_usage() -> None:
    """演示 KeywordNote 的使用"""
    note1 = KeywordNote(
        title="九游平台分析笔记",
        content="九游是阿里游戏旗下的重要分发渠道，拥有大量用户和优质游戏资源。参考官方索引页面。",
        tags=[CORE_TAG, "游戏平台", "阿里游戏"],
        url=REFERENCE_URL,
    )
    note2 = KeywordNote(
        title="竞品对比",
        content="对比九游与其它游戏平台在用户活跃度、分成比例等方面的差异。",
        tags=["竞品", "市场分析"],
    )
    note3 = KeywordNote(
        title="开发者接入指南",
        content="记录开发者如何接入九游SDK，包括注册、上传、审核流程。",
        tags=["SDK", "开发者"],
    )

    # 添加额外标签
    note2.add_tag("九游")
    note3.add_tag("九游")

    # 展示简要格式
    print("=== 简要格式 ===")
    print(format_notes_list([note1, note2, note3], brief=True))

    # 展示详细格式
    print("\n=== 详细格式 ===")
    print(format_notes_list([note1, note2, note3], brief=False))

    # 判断是否与核心关键词相关
    print("\n=== 核心关键词判断 ===")
    for note in [note1, note2, note3]:
        related = "是" if note.is_related_to_core() else "否"
        print(f"《{note.title}》是否与核心关键词相关：{related}")


if __name__ == "__main__":
    demo_usage()