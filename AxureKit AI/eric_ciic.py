"""eric-ciic | Convert a business prototype header on a new copy, preserving its body."""
import argparse
from pathlib import Path
import re
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent / "engine" / "scripts"))
from rp_dsl import SOURCE_ALIAS, SOURCE_ALIASES, dsl_to_spec, source_identifier

def convert(text, upstream=False):
    origin = source_identifier(text)
    if origin not in (*SOURCE_ALIASES, "rp/1"):
        raise ValueError("无法识别业务原型稿文件头")
    target = "rp/1" if upstream else SOURCE_ALIAS
    pattern = r"(?m)^([ \t]*)" + re.escape(origin) + r"(?=\s|:|$)"
    result, count = re.subn(pattern, lambda m:m.group(1)+target, text, count=1)
    if count!=1 or source_identifier(result)!=target or dsl_to_spec(text)!=dsl_to_spec(result):
        raise ValueError("转换前后语义不一致，未写入文件")
    return result

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description="转换业务原型稿文件头，保留原稿。")
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--upstream",action="store_true",help="输出原版 return_rp 可读的源稿")
    args=parser.parse_args()
    if args.input.suffix!=".rp1" or args.output.suffix!=".rp1":
        parser.error("输入和输出均应为 .rp1 文件")
    data=convert(args.input.read_bytes().decode("utf-8-sig"),args.upstream)
    try:
        with args.output.open("xb") as f:
            f.write(data.encode("utf-8"))
    except FileExistsError:
        parser.error("输出文件已存在。请选择新文件名，原文件未改动。")
    print(args.output)
