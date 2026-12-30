"""Compile the project and compare the RP/1 reference runtime with an independent case list."""
import argparse
import datetime
import json
import os
from pathlib import Path
from share import RELEASE_VERSION
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
ENGINE = ROOT / 'engine' / 'scripts'


def read(file):
    return json.loads(file.read_text(encoding='utf-8-sig'))


def invoke(*args):
    result = subprocess.run(args, capture_output=True, encoding='utf-8', errors='replace',
                            env=dict(os.environ, PYTHONUTF8='1', PYTHONDONTWRITEBYTECODE='1'))
    if result.returncode:
        raise SystemExit((result.stderr or result.stdout).strip())
    if result.stderr:
        print(result.stderr, file=sys.stderr)
    return json.loads(result.stdout)


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('project', nargs='?', default='workbench', help='项目文件夹')
    parser.add_argument('--native', action='store_true', help='尝试生成 .rp 并读回')
    args = parser.parse_args()
    project = (ROOT / args.project).resolve()
    scope = read(project / 'scope.json')
    source, tests = project / 'source.rp1', project / 'tests.json'
    cases = read(tests)['scenarios']
    expected = scope['cases']
    require(scope['pages'] and cases, '尚无业务页面或离线用例。请先完成 P04、P04-C，在 P05 填入页面和用例后再运行。')
    ids = [s['id'] for s in cases]
    require(expected and len(ids) == len(set(ids)) and set(ids) == set(expected),
            f'用例重复或与范围不符。缺少 {set(expected)-set(ids)}，未登记 {set(ids)-set(expected)}')
    require(scope['target'] == 11, '本团队项目统一使用 Axure RP 11，请核对 scope.json 和源稿 target=11')
    out = project / 'build' / datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    out.mkdir(parents=True, exist_ok=False)
    print(f'本次输出 {out}', flush=True)
    result = invoke(sys.executable, ENGINE/'proto.py', 'compile', '--spec', source,
                    '--out-dir', out/'bundle', '--strict-audit')
    require(result.get('structural_ok') and result.get('aesthetic_ok'), str(result))
    plan = out/'bundle'/'compile-plan.json'
    data = read(plan)
    pages = [p['slug'] for p in data['pages']]
    require(data['target'] == scope['target'], '编译计划与范围中的 Axure 版本不同')
    require(pages == scope['pages'], f'页面范围或顺序变化，实际为 {pages}')
    trace = invoke(sys.executable, ENGINE/'rp_acceptance.py', 'trace', '--source', source, '--plan', tests)
    report = [f"# {scope['name']} · 离线验证", '',f"AxureKit AI {RELEASE_VERSION} · Axure RP 11", '', f"编译计划 RP {data['target']}，共 {len(pages)} 页。结构和样式规则检查通过。", '',
              '## 参考模型用例', '']
    failures = []
    for case in trace['scenarios']:
        end = case['states'][-1]
        name = case['id']
        assertions = case.get('assert', {})
        require(any(assertions.values()) and case['steps'] and case.get('page') in pages,
                f'{name} 需要操作、预期页面和具体断言')
        checks = [('page', end['page'], case['page'])]
        for group, values in assertions.items():
            for key, value in values.items():
                checks.append((key, end[group].get(key), value))
        mismatch = [f'{k} 期望 {v!r}，得到 {a!r}' for k,a,v in checks if type(a) != type(v) or a != v]
        status = '失败' if mismatch else '通过'
        report.append(f"- {status} ｜ {name} ｜ {expected[name]}")
        failures.extend(f'{name} {m}' for m in mismatch)
    report += failures
    report += ['', '此处只检查登记的场景与预期。未验证 Axure 界面、保存重开、真实预览或业务方视觉认可。']
    path = out/'report.md'
    path.write_text('\n'.join(report), encoding='utf-8')
    from html import escape
    from urllib.parse import quote
    title=escape(f"AxureKit AI {RELEASE_VERSION} · "+str(scope["name"]))
    html=['<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>'+title+'</title>',
          '<style>body{background:#f5f7fb;color:#202735;font:15px/1.7 "Microsoft YaHei",sans-serif;margin:0 auto;max-width:1460px;padding:28px}a{color:#0042ff;text-decoration:none;margin:6px 12px 6px 0;display:inline-block}img{width:100%;display:block}section,details{padding:18px;background:white;border-radius:8px;margin:14px 0}pre{white-space:pre-wrap}</style>',
          f'<h1 id="top">{title}</h1><p>RP 11 · {len(pages)} 页 · 初始状态静态预览，交互请在原生工程中核验。</p>',
          '<details><summary>离线用例及结果</summary><pre>'+escape(chr(10).join(report))+'</pre></details>']
    sheets=[]
    for idx,item in enumerate(data['pages'],1):
        label=escape(str(item['pageName']))
        png=quote(str(item['slug']),safe='')+'@2x.png'
        html.append(f'<a href="#p{idx}">{idx:02}　{label}</a>')
        sheets.append(f'<section id="p{idx}"><a href="#top">目录 ↑</a> {idx:02}　{label}<a href="bundle/{png}"><img src="bundle/{png}" alt="{label}" loading="lazy"></a></section>')
    (out/'review.html').write_text(''.join(html+sheets)+'</html>', encoding='utf-8')
    print(chr(10).join(report))
    require(not failures, '存在不符，停止生成 Axure 原型文件')
    if args.native:
        rp = out/'prototype.rp'
        invoke('node', ENGINE/'proto.mjs', 'build-rp', '--backend', 'native', '--plan', plan, '--out', rp)
        info = invoke('node', ENGINE/'rp-read.mjs', rp, '--json')
        counts = info['counts']
        require(int(info['version']) == data['target'] and counts['pages'] == len(pages)
                and not any(counts[k] for k in ('danglingRefs','sentinelSlotsNonZero','problems')),
                f'Axure 文件版本、页数或结构检查有误 {counts}')
        summary = f"Axure 文件结构检查通过 · RP {info['version']}，{counts['pages']} 页，{counts['widgets']} 个元件，{counts['interactions']} 个交互。仍需在目标 Axure 中实测。"
        with path.open('a', encoding='utf-8') as f:
            f.write('\n\n'+summary+'\n')
        print(summary)


if __name__ == '__main__':
    main()
