// eric-ciic: check the exact template to be distributed, without modifying it.
import { createHash } from 'node:crypto';
import { lstatSync, readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { detectFileVersion, sharedTemplate11 } from './version.mjs';
import { readRp } from './rp-read.mjs';
import { readRecords } from './rp-records.mjs';
import { field, parsePayload } from './parse-payload.mjs';

export function checkSharedTemplate(path = sharedTemplate11) {
    if (!lstatSync(path).isFile()) throw new Error('共享模板必须是独立的 .rp 文件。');
    const data = readFileSync(path);
    const version = detectFileVersion(data);
    if (version !== 11) throw new Error('模板为 RP ' + version + '，需要 RP 11。');
    const doc = readRp(data, {path});
    const c = doc.counts;
    const pages = readRecords(data).filter(r => r.className === 'Axure:Page');
    if (c.pages !== 1 || pages.length !== 1 || pages[0].index !== doc.pages[0]?.record)
        throw new Error('共享模板需要一个空白页面，当前页数为 ' + c.pages + '。');
    for (const k of ['widgets','masters','panelStates','interactions','actions','annotations',
                     'danglingRefs','sentinelSlotsNonZero','problems']) {
        if (c[k] !== 0) throw new Error('模板含内容或结构异常：' + k + '=' + c[k] + '。请使用新建的空白工程。');
    }
    if (doc.globalVariables.some(v => v.name !== 'OnLoadVariable' || v.value))
        throw new Error('共享模板不能包含自定义变量或已填写的变量值。');
    const graph = parsePayload(pages[0]);
    const page = [...graph.objects.values()].find(o => o.className === 'Axure:Page');
    const diagram = page && graph.objects.get(field(page.body,'diagram')?.value);
    if (!diagram || (field(diagram.body,'diagram-objects')?.items?.length ?? 0))
        throw new Error('空白页的图形结构不正确或还含有对象。');
    return {version, pages:c.pages, widgets:c.widgets, sha256:createHash('sha256').update(data).digest('hex')};
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
    try {
        console.log(JSON.stringify(checkSharedTemplate()));
    } catch (err) {
        console.error(err.code === 'ENOENT' ? '尚未放入 templates/blank.rp。' : '共享模板检查失败：' + err.message);
        process.exitCode = 1;
    }
}
