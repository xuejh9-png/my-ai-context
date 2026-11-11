#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
X5 数据查看器 · 一键版构建脚本

作用：把「X5 安全版中文数据查看器」改造成"打开即自动载入"的单文件版本。

做法（不改动任何原始数据）：
  1. 读入三份 .gz 原始文件，按原样 base64 内嵌进 HTML，不重算、不改字段；
  2. 页面文案改成"已内置，自动载入"；
  3. 追加自动载入脚本：按 ① 实验标签 → ② 客户档案 → ③ 历史汇总 的顺序，
     调用查看器自身的 loadLabels / loadClients / loadPurchases。

⚠️ 数据边界：产出的 HTML 含客户级逐条记录，按本项目 PROJECT_CONTEXT.md 的约定
   **不得上传 GitHub**（"不上传客户级原始数据或预测；数据再分发许可尚未核实"）。
   本脚本与 viewer_base.html 可以入库，产出的 HTML 只在本地使用。

默认输入（本机缓存，不随仓库分发）：
  ~/Library/Caches/thesis-x5-audit/uplift_train.csv.gz
  ~/Library/Caches/thesis-x5-audit/clients.csv.gz
  ~/Library/Caches/thesis-x5-audit/history-main/candidate_history_profiles.csv.gz

用法：
  python3 build_oneclick.py                          # 输出到脚本同目录
  python3 build_oneclick.py --out /tmp/x.html        # 指定输出
  python3 build_oneclick.py --cache /path/to/cache   # 指定数据目录
"""
import argparse
import base64
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DEFAULT_CACHE = pathlib.Path.home() / "Library/Caches/thesis-x5-audit"

FILES = [
    ("b64-label", "uplift_train.csv.gz"),
    ("b64-clients", "clients.csv.gz"),
    ("b64-purchases", "history-main/candidate_history_profiles.csv.gz"),
]

# 文案替换：(原文, 新文)。每条必须命中且仅命中 1 次，否则中止——避免上游改版后静默失效。
REPLACEMENTS = [
    (
        "<p>不用解压、不用 Python，也不用读英文 CSV。选择本机小型 .gz 数据文件，就可以查看 20 万名实验客户及按客户汇总的历史购买情况。请勿将 670 MB 的购买明细直接交给浏览器。所有处理都在你的浏览器本地完成，不会上传客户记录。</p>",
        "<p>本页已内置三份数据（实验标签 / 客户档案 / 预实验历史消费汇总，合计约 22 MB 压缩），<strong>打开即自动载入</strong>：不用选文件、不用解压、不用 Python。670 MB 的购买明细不在本页里，也不需要再下载。所有计算都在你这台 Mac 的浏览器本地完成，不上传任何客户记录。</p>",
    ),
    (
        '<h2>第 1 步 · 把下载的原始文件直接选进来</h2><p class="small">先选择 <code>uplift_train.csv.gz</code> 和 <code>clients.csv.gz</code>。第三项请使用此前预实验已汇总的 <code>candidate_history_profiles.csv.gz</code>（约 13 MB），不要再选择 670 MB 的 <code>purchases.csv.gz</code>。所有文件都无需解压。</p>',
        '<h2>第 1 步 · 三份数据已内置，打开自动载入</h2><p class="small">内置：<code>uplift_train.csv.gz</code>（1.18 MB）、<code>clients.csv.gz</code>（7.63 MB）、<code>candidate_history_profiles.csv.gz</code>（13.1 MB，预实验已汇总，非 670 MB 明细）。载入时下方三行状态会依次变成结果文字；若想换成别的数据，仍可在每一项里手动选择文件替换。</p>',
    ),
    (
        '<div class="state" id="status-label">尚未加载；下方先展示 50 行公开真实样本</div>',
        '<div class="state" id="status-label">等待自动载入…</div>',
    ),
    (
        '<div class="state" id="status-clients">尚未加载</div>',
        '<div class="state" id="status-clients">等待自动载入…</div>',
    ),
    (
        '<div class="state" id="status-purchases">尚未加载；请选 candidate_history_profiles.csv.gz，不要选 purchases.csv.gz</div>',
        '<div class="state" id="status-purchases">等待自动载入…</div>',
    ),
    (
        '<div class="note"><strong>安全提醒：</strong>旧版查看器让浏览器直接处理 4,578 万行商品记录，容易内存耗尽崩溃。新版<strong>拒绝加载超过 40 MB 的历史交易原始文件</strong>。在 Mac Finder 按 <strong>Command+Shift+G</strong>，输入 <code>~/Library/Caches/thesis-x5-audit/history-main/</code>，查找 <code>candidate_history_profiles.csv.gz</code>，将它选入第③项。如果没有缓存，请先用配套的 <code>X5_一键汇总完整客户表.command</code> 在本地生成 CSV，再直接用 Excel 打开。原始文件不会上传网络。</div>',
        '<div class="note"><strong>数据说明：</strong>内置的第三项取自本机缓存 <code>~/Library/Caches/thesis-x5-audit/history-main/candidate_history_profiles.csv.gz</code>，这是此前预实验已经汇总好的客户级历史消费表（400,162 名客户、45,786,568 行商品记录、8,045,229 笔独立交易），与原项目记录逐项核对一致。<strong>不需要</strong>把 670 MB 的 <code>purchases.csv.gz</code> 交给浏览器。手动替换历史文件时，超过 40 MB 的原始明细仍会被拦截，以防内存耗尽。原始数据不会上传网络。</div>',
    ),
    (
        "本地教学查看器 · 大文件安全防护版 · 请使用历史客户汇总缓存 · 内置 50 人样本，完整表需选择本地文件",
        "本地教学查看器 · 一键内置数据版 · 已内置 20 万实验客户与预实验历史消费汇总 · 数据全程留在本机",
    ),
]

AUTOLOAD = r"""
/* ===== 一键版追加：打开页面后按 ①→②→③ 顺序自动载入内置数据 ===== */
async function _b64ToFile(id,name){
  const raw=document.getElementById(id).textContent.trim();
  const bin=atob(raw);
  const u8=new Uint8Array(bin.length);
  for(let i=0;i<bin.length;i++)u8[i]=bin.charCodeAt(i);
  return new File([u8],name,{type:'application/gzip'});
}
(async function autoLoad(){
  const detail=document.getElementById('status-detail');
  try{
    detail.textContent='正在从内置数据载入：① 实验标签…';
    await loadLabels(await _b64ToFile('b64-label','uplift_train.csv.gz'));
    detail.textContent='正在载入：② 客户档案（40 万行，约数秒）…';
    await loadClients(await _b64ToFile('b64-clients','clients.csv.gz'));
    detail.textContent='正在载入：③ 历史消费汇总（13 MB 压缩）…';
    await loadPurchases(await _b64ToFile('b64-purchases','candidate_history_profiles.csv.gz'));
    if(s.mode==='full'&&s.hasClients&&s.hasPurchases){
      for(const id of ['file-label','file-clients','file-purchases']){
        const el=document.getElementById(id);
        if(el)el.style.display='none';
      }
      detail.textContent='三份数据已全部载入：'+human(s.rows.length)+' 名实验客户；历史汇总覆盖 '+human(s.stats.purchases)+' 行商品记录、'+human(s.stats.transactions)+' 笔独立交易。按「历史消费从高到低」排序即可看到消费最高的客户。';
    }else{
      detail.textContent='自动载入未全部完成，请查看上方三项状态；也可手动选择文件重试。';
    }
  }catch(e){
    detail.textContent='自动载入失败：'+e.message+'（请手动选择三个文件，或重新生成此页面）';
  }
})();
</script>"""


def main() -> int:
    ap = argparse.ArgumentParser(description="构建 X5 查看器一键版")
    ap.add_argument("--base", default=str(HERE / "viewer_base.html"),
                    help="查看器基础版 HTML（默认与脚本同目录的 viewer_base.html）")
    ap.add_argument("--cache", default=str(DEFAULT_CACHE), help="三份 .gz 所在目录")
    ap.add_argument("--out", default=str(HERE / "X5数据查看器_一键版.html"), help="输出路径")
    args = ap.parse_args()

    base = pathlib.Path(args.base)
    cache = pathlib.Path(args.cache)
    out = pathlib.Path(args.out)

    if not base.exists():
        print("找不到基础版 HTML：%s" % base, file=sys.stderr)
        return 1
    html = base.read_text(encoding="utf-8")

    for old, new in REPLACEMENTS:
        n = html.count(old)
        if n != 1:
            print("文案锚点命中 %d 次（预期 1）：%s" % (n, old[:60]), file=sys.stderr)
            return 1
        html = html.replace(old, new)

    blocks = []
    for dom_id, rel in FILES:
        p = cache / rel
        if not p.exists():
            print("缺少数据文件：%s" % p, file=sys.stderr)
            return 1
        b64 = base64.b64encode(p.read_bytes()).decode("ascii")
        blocks.append('<script type="application/octet-stream" id="%s">%s</script>' % (dom_id, b64))
        print("内嵌 %-46s %10d 字节" % (rel, p.stat().st_size))

    anchor = "<script>"
    if html.count(anchor) != 1:
        print("主脚本锚点命中 %d 次（预期 1）" % html.count(anchor), file=sys.stderr)
        return 1
    html = html.replace(anchor, "\n".join(blocks) + "\n" + anchor)

    tail = "</script>"
    idx = html.rfind(tail)
    if idx < 0:
        print("找不到脚本结束标记", file=sys.stderr)
        return 1
    html = html[:idx] + AUTOLOAD + html[idx + len(tail):]

    out.write_text(html, encoding="utf-8")
    print("已生成：%s（%.1f MB）" % (out, out.stat().st_size / 1048576))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
