"""批量重命名核心逻辑：纯函数实现，不依赖界面，方便跨平台自动测试。"""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass
class RenameItem:
    src: Path
    dst: Path

    @property
    def changed(self) -> bool:
        return self.src.name != self.dst.name


def build_plan(
    files: list[str | Path],
    prefix: str = "",
    suffix: str = "",
    find: str = "",
    replace: str = "",
    start_num: int | None = None,
    num_digits: int = 3,
) -> list[RenameItem]:
    """根据规则生成重命名计划（不真正改文件）。

    规则：先查找替换文件名主体 -> 加序号 -> 加前缀 -> 加后缀，扩展名保持不变。
    若目标文件名已存在于目录中，自动追加 _1、_2 避免覆盖已有文件。
    """
    items: list[RenameItem] = []
    used_targets: set[Path] = set()
    num = start_num

    for f in files:
        src = Path(f)
        stem = src.stem
        ext = src.suffix

        if find:
            stem = stem.replace(find, replace)
        if num is not None:
            stem = f"{stem}_{str(num).zfill(num_digits)}"
            num += 1
        new_name = f"{prefix}{stem}{suffix}{ext}"
        dst = src.parent / new_name

        # 避免覆盖目录里已存在的其他文件
        counter = 1
        candidate = dst
        while (candidate != src and candidate.exists()) or candidate in used_targets:
            candidate = src.parent / f"{prefix}{stem}{suffix}_{counter}{ext}"
            counter += 1
        dst = candidate
        used_targets.add(dst)
        items.append(RenameItem(src=src, dst=dst))

    return items


def apply_plan(plan: list[RenameItem]) -> list[tuple[Path, Path]]:
    """执行重命名，返回 [(旧路径, 新路径)]，仅记录实际发生改名的文件用于撤销。"""
    done: list[tuple[Path, Path]] = []
    # 先改成临时名再改成目标名，避免交换文件名时互相覆盖
    temps: list[tuple[Path, Path, Path]] = []
    for idx, item in enumerate(plan):
        if not item.changed or not item.src.exists():
            continue
        tmp = item.src.parent / f".__rename_tmp_{os.getpid()}_{idx}"
        item.src.rename(tmp)
        temps.append((tmp, item.dst, item.src))

    for tmp, dst, orig_src in temps:
        tmp.rename(dst)
        done.append((orig_src, dst))
    return done


def undo_rename(done: list[tuple[Path, Path]]) -> int:
    """撤销上一次改名，返回恢复数量。"""
    count = 0
    for src, dst in reversed(done):
        if dst.exists() and not src.exists():
            dst.rename(src)
            count += 1
    return count


def list_files(folder: str | Path) -> list[Path]:
    """列出目录下的所有文件（不含子目录），按文件名排序。"""
    p = Path(folder)
    return sorted([f for f in p.iterdir() if f.is_file()], key=lambda x: x.name.lower())
