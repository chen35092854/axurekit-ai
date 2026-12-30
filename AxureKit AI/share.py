"""Create a relocatable release of the standard library; never include customer projects."""
import argparse
import datetime
import hashlib
import json
import re
from pathlib import Path
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parent
TEMPLATE = "templates/blank.rp"
RELEASE_VERSION = "V0.7.3"


def check_release_version(files):
    # The library has its own version in library/tokens.json.
    labels = ["00-AxureKit AI 使用手册.html", "操作手册/01-可复制提示词.txt",
              ".agents/skills/enterprise-axure/SKILL.md",
              ".codebuddy/skills/enterprise-axure/SKILL.md", "README.md", "使用指南.md"]
    labels.extend(name for name in files if name.startswith("操作手册/场景/") and name.endswith(".html"))
    for name in labels:
        versions = re.findall(r"(?:手册|提示词|团队原型工作流 ·|发布版本) (V[0-9]+[.][0-9]+[.][0-9]+)",
                              files.get(name, b"").decode("utf8"))
        if set(versions) != {RELEASE_VERSION}:
            raise SystemExit(f"请核对 {name} 的发布版本，应为 {RELEASE_VERSION}。")


def load_template():
    path = ROOT/TEMPLATE
    if not path.is_file():
        raise SystemExit("未生成分享包。请维护者将可共享的 RP 11 单页空白工程保存为 templates/blank.rp。仅分享离线功能可执行 python -X utf8 share.py --offline。")
    if path.is_symlink() or path.resolve() != path:
        raise SystemExit("模板必须直接放在 templates 目录中，不能使用外部链接。")
    try:
        result = subprocess.run(["node", str(ROOT/"engine/scripts/check-template.mjs")],
                                cwd=ROOT, capture_output=True, encoding="utf-8", errors="replace")
    except FileNotFoundError:
        raise SystemExit("检查模板需要 Node.js 18 或更高版本。")
    if result.returncode:
        raise SystemExit(result.stderr.strip())
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != json.loads(result.stdout)["sha256"]:
        raise SystemExit("校验期间模板发生变化，请重新打包。")
    return data


def main():
    cli=argparse.ArgumentParser(description="打包标准资产和经检查的 RP 11 空白工程")
    cli.add_argument("--offline",action="store_true",help="仅分享标准资产，排除所有 .rp 文件")
    cli.add_argument("--check",action="store_true",help="检查文件，不生成压缩包")
    args=cli.parse_args()
    from sync_manual import sync
    try:
        sync()
    except (ValueError, KeyError, OSError) as exc:
        raise SystemExit(f"手册检查失败：{exc}") from exc
    template = None if args.offline else load_template()
    manifest = (ROOT/"release-files.txt").read_text(encoding="utf8").splitlines()
    fixed = {}
    for name in manifest:
        path = ROOT/name
        if (not path.is_file() or path.resolve()!=path or not path.resolve().is_relative_to(ROOT)
            or name!=path.relative_to(ROOT).as_posix() or path.suffix.lower() in {".rp",".rplib",".key",".exe",".dll"}
            or set(path.relative_to(ROOT).parts) & {"模拟资料","projects","build","输出",".git","__pycache__"}):
            raise SystemExit(f"标准文件缺失或路径不允许：{name}")
        fixed[name]=path.read_bytes()
    if "engine/LICENSE" not in fixed or len(fixed)!=len(manifest):
        raise SystemExit("发布清单缺少许可或含重复文件。")
    if template is not None:
        fixed[TEMPLATE]=template
    if fixed[".agents/skills/enterprise-axure/SKILL.md"] != fixed[".codebuddy/skills/enterprise-axure/SKILL.md"]:
        raise SystemExit("Codex 与 WorkBuddy 技能内容不一致。")
    check_release_version(fixed)
    from sync_manual import read_prompts
    for name in ("index.html", "看板与驾驶舱.html"):
        bundle = fixed[name].decode("utf8")
        for key, value in (("release", RELEASE_VERSION), ("prompts", read_prompts())):
            expected = json.dumps({key: value}, ensure_ascii=False, separators=(",", ":"))[1:-1]
            if expected.replace("</", "<\\/") not in bundle:
                raise SystemExit(f"{name} 中的版本或提示词已过期，请先运行 python -B gallery/build.py。")
    mode="-offline" if args.offline else ""
    print("离线版，不含 .rp" if args.offline else "团队版，RP 11 单页空白模板已通过结构检查")
    if args.check:
        return
    now=datetime.datetime.now()
    base=f"AxureKit AI-RP11-{RELEASE_VERSION}{mode}-{now:%Y%m%d-%H%M}"
    target=ROOT.parent/f"{base}.zip"
    if target.exists():
        target=ROOT.parent/f"{base}{now:%S-%f}.zip"
    prefix="AxureKit AI/"
    with zipfile.ZipFile(target,"x",compression=zipfile.ZIP_DEFLATED) as z:
        for name,data in fixed.items():
            z.writestr(prefix+name,data)
    with zipfile.ZipFile(target) as z:
        if z.testzip() or set(z.namelist())!={prefix+name for name in fixed} or any(z.read(prefix+n)!=data for n,data in fixed.items()):
            raise SystemExit("压缩包复核失败，请勿分发。")
    print("发布包已复核",target)


if __name__=="__main__":
    main()
