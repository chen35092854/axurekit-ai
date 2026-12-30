"""Keep the offline HTML prompts in sync with the single plain-text source."""
import argparse
import html
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
MANUAL = ROOT / "操作手册"
SCENES = {
    "01-首次使用": ("01",),
    "02-新建正式项目": ("03", "04", "04-C", "05"),
    "04-生成原型与验收": ("07", "08"),
}
SCENES["06-工资预警练习"] = sum(SCENES.values(), ())
SCENES["05-问题排查"] = ("09",)
BLOCK = re.compile(r'(<div (?:class="script" )?id="p([0-9]+(?:-C)?)">)(.*?)(</div>)', re.S)


def read_prompts():
    text = (MANUAL / "01-可复制提示词.txt").read_text(encoding="utf-8-sig")
    prompts = {}
    for key, title, body in re.findall(
        r'^P(\d+(?:-[A-Z])?)  ([^\n]+)\n(.*?)(?=^P\d+(?:-[A-Z])?  |\Z)', text, re.M | re.S
    ):
        if key in prompts or not body.strip():
            raise ValueError(f"P{key} 重复或为空")
        prompts[key] = (title, body.strip())
    return prompts


def prompt_body(scene, key, prompts):
    body = prompts[key][1]
    if scene.startswith("06-") and key == "03":
        body = body.split("简要提示")[0] + (
            "这是工资预警练习。请提示将另行提供的三份 V1.1 模拟文档原样复制到 input/，"
            "无需真实资料。截图可选，未提供时用中智标准。等我发送 P04，本轮不分析、不画图。")
    return body


def sync(write=False):
    prompts = read_prompts()
    changes = {}
    if set(prompts) != {key for keys in SCENES.values() for key in keys} | {"03-B", "06"}:
        raise ValueError("请核对主流程、续做和排障提示词编号。")
    for scene, keys in SCENES.items():
        path = MANUAL / "场景" / (scene + ".html")
        source = path.read_text(encoding="utf8")
        if tuple(m[1] for m in BLOCK.findall(source)) != keys:
            raise ValueError(f"{scene} 的提示词编号或顺序有误")
        updated = BLOCK.sub(
            lambda m: m[1] + html.escape(prompt_body(scene, m[2], prompts), quote=False) + m[4], source
        )
        for key in keys:
            label = html.escape(prompts[key][0], quote=False)
            updated = re.sub(
                rf'(<strong>P{key}　)[^<]+(</strong><button data-p="{key}")',
                lambda m: m[1] + label + m[2], updated
            )
        if updated != source:
            changes[path] = updated
    if changes and not write:
        raise ValueError("提示词与 01-可复制提示词.txt 不一致，请执行 python3 -B -X utf8 sync_manual.py --write 后复核：" +
                         "、".join(p.name for p in changes))
    for path, content in changes.items():
        path.write_bytes(content.encode("utf8"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="核对正式流程和工资预警练习的提示词")
    parser.add_argument("--write", action="store_true", help="按 01-可复制提示词.txt 同步 HTML")
    sync(parser.parse_args().write)
    print("正式流程与独立练习的提示词一致。")
