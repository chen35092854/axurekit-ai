"""Initialize an empty RP 11 project without copying example data."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description="新建独立空白项目，保留标准库与既有项目。")
    parser.add_argument("name", help="项目代号")
    themes = json.loads((ROOT / "library/tokens.json").read_text(encoding="utf8"))
    parser.add_argument("--theme", choices=tuple(themes["themes"]), default=themes["theme"],
                        help="项目的基础主题，默认 consulting。客户视觉在需求确认时确定。")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]{0,49}", args.name) or re.fullmatch(
            r"CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9]", args.name, re.I):
        parser.error("请用英文字母开头的 1 至 50 位代号，只含字母、数字、短横线或下划线，避开系统保留名。")
    projects = ROOT / "projects"
    if projects.resolve() != projects:
        parser.error("请核对 projects 目录，不通过链接创建项目。")
    dest = projects / args.name
    try:
        dest.mkdir(parents=True, exist_ok=False)
    except FileExistsError:
        parser.error("项目已存在，未改动任何文件。续做请使用 P03-B。")
    (dest / "input").mkdir()
    scope = {"name": args.name, "target": 11, "pages": [], "cases": {}}
    for name, data in [("scope.json", scope), ("tests.json", {"scenarios": []})]:
        (dest / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
    (dest / "source.rp1").write_text(
        f'RP/eric target=11 name="{args.name}" domain=web theme=enterprise-light\n', encoding="utf8")
    (dest / "matrix.md").write_text(
        f"# {args.name} · 需求追踪表\n\n项目代号 {args.name}　|　基础主题 {args.theme}\n\n"
        "项目名称、需求版本、原型版本和制作范围待记录。\n\n"
        "## 视觉依据\n\n优先采用本项目可用的客户视觉。无客户视觉时使用中智标准。"
        "记录来源、适用页面、组件和差异。\n\n"
        "## 需求与验收\n\n| 需求编号 | 来源 | 模块 | 页面与控件 | 角色和状态 | 用例 | 进度 |\n"
        "|---|---|---|---|---|---|---|\n", encoding="utf8")
    print(f"已新建空白项目（0 页，0 条用例）。资料目录 {dest / 'input'}。放好资料后发送 P04。")


if __name__ == "__main__":
    main()
