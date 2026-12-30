"""Read-only environment check for the Windows/macOS RP 11 team kit."""
import sys

sys.dont_write_bytecode = True
import importlib
import json
import os
import platform
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Use the same resource and template resolvers as run.py --native.
PROBE = """
import {installRoot, detectFileVersion, sharedTemplate11} from './engine/scripts/version.mjs';
import {resolveBlankTemplate} from './engine/scripts/blank-template.mjs';
import {checkSharedTemplate} from './engine/scripts/check-template.mjs';
import {join} from 'node:path';
import {openSync, readSync, closeSync} from 'node:fs';
const result = {};
try {
    const file = resolveBlankTemplate(11);
    if (file !== sharedTemplate11) {
        checkSharedTemplate(file);
        throw Error('模板被环境变量替换，请核对 AXURE_BLANK_TEMPLATE 或 AXURE_BLANK_TEMPLATE_RP11');
    }
    result.template = file;
} catch (e) { result.templateError = e.message; }
try {
    const file = join(installRoot(11),'Libraries','Default.rplib');
    const fd = openSync(file,'r');
    const header = Buffer.alloc(8);
    try { readSync(fd,header,0,8,0); } finally { closeSync(fd); }
    if (detectFileVersion(header) !== 11) throw Error('元件库版本不是 RP 11');
    result.library = file;
} catch (e) { result.libraryError = e.message; }
console.log(JSON.stringify(result));
"""

def check(name, ok, detail):
    print("通过" if ok else "待处理", "·", name, "·", detail)
    return bool(ok)

def python_check():
    if not check("Python", sys.version_info >= (3, 10), f"{platform.python_version()}，需要 3.10+，当前为 {sys.executable}"):
        return False
    from importlib.metadata import version
    ready = True
    requirements = ROOT / "engine/requirements.txt"
    if not requirements.is_file():
        return check("依赖清单", False, "请完整解压资产包")
    for item in requirements.read_text(encoding="utf8").splitlines():
        if not item.strip() or item.startswith("#"):
            continue
        try:
            name, minimum = item.split(">=")
            current = version(name)
            actual = tuple(map(int, re.match(r"\d+(?:\.\d+)*", current).group().split(".")))
            importlib.import_module({"Pillow":"PIL.ImageFont", "scipy":"scipy.ndimage"}.get(name,name))
            ready &= check(item, actual >= tuple(map(int, minimum.split("."))), current)
        except Exception as err:
            ready &= check(item, False, str(err))
    try:
        sys.path.insert(0, str(ROOT/"engine/scripts"))
        from proto import load_font
        font = load_font(16)
        glyphs = [bytes(font.getmask(c)) for c in "中智薪酬"]
        ready &= check("中文预览字体", len(set(glyphs)) == 4 and all(any(g) for g in glyphs),
                       " ".join(font.getname()) + "，请在样例中复核中文显示")
    except Exception as err:
        ready &= check("预览引擎及字体", False, str(err))
    return ready

def native_check():
    node = shutil.which("node")
    if not node:
        return check("Node.js", False, "当前任务找不到 node，需要 18+。请 IT 核对安装和 PATH，重新打开 AI 工具。")
    def run(*args):
        proc = subprocess.run([node,*args], cwd=ROOT, timeout=30, capture_output=True,
                              encoding="utf8", errors="replace")
        if proc.returncode:
            raise RuntimeError(proc.stderr.strip() or proc.stdout.strip())
        return proc.stdout.strip()
    try:
        version = run("--version")
        if not check("Node.js 18+", int(version.lstrip("v").split(".")[0]) >= 18, version):
            return False
        result = json.loads(run("--input-type=module", "-e", PROBE))
    except Exception as err:
        return check("Axure 资源检查", False, str(err))
    template = check("团队单页空白模板", "template" in result, result.get("template") or result.get("templateError"))
    library = check("Axure RP 11 默认元件库", "library" in result, result.get("library") or result.get("libraryError"))
    if not library:
        print("请核对 AXURE_INSTALL_ROOT_RP11 或 AXURE_APP_RP11。后者在 Mac 指向 .app，在 Windows 指向安装目录。")
    return template and library

def main():
    system = {"win32":"Windows", "darwin":"macOS"}.get(sys.platform)
    print("环境自检 ·", system or sys.platform, platform.machine(), "·", ROOT)
    if not system:
        print("请改用 Windows 或 macOS 本地任务，远程容器可能看不到本机 Axure。")
        return 2
    missing = [f for f in ("run.py","start.py","engine/scripts/proto.py","workbench/source.rp1",
                            "workbench/tests.json","workbench/scope.json","library/tokens.json")
               if not (ROOT/f).is_file()]
    base = check("标准工程", not missing, "、".join(missing) if missing else "核心文件齐全")
    for folder in (".agents",".codebuddy"):
        if not (ROOT/folder/"skills/enterprise-axure/SKILL.md").is_file():
            print("提示 · 缺少", folder, "技能文件夹，请重新完整解压，避免只复制可见文件。")
    base &= check("目录写入权限初检", os.access(ROOT,os.W_OK), "未创建测试文件，实际写入以生成结果为准")
    base &= python_check()
    native = native_check() and base
    print("静态预览准备", "通过" if base else "待处理")
    print("生成 Axure 原型文件的条件", "通过" if native else "待处理")
    print("未生成 .rp，未测试 Axure 授权、界面、保存或预览。此次仅检查环境，不安装软件。")
    return 0 if native else (1 if base else 2)

if __name__ == "__main__":
    sys.exit(main())
