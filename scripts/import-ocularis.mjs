// 把 ocularis 主仓快照导入为 data-docs 项目目录。
// 由 ocularis CI 调用；此处为一次性导入脚本。
import { cpSync, existsSync, mkdirSync, readFileSync, writeFileSync, rmSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const SRC = resolve(process.argv[2] || join(ROOT, '.cache', 'ocularis-snapshot'));
const OUT = join(ROOT, 'projects', 'ocularis');

if (!existsSync(join(SRC, 'manifest.json'))) {
  console.error(`缺少快照 manifest: ${SRC}/manifest.json`);
  process.exit(1);
}

const srcManifest = JSON.parse(readFileSync(join(SRC, 'manifest.json'), 'utf8'));
rmSync(OUT, { recursive: true, force: true });
mkdirSync(OUT, { recursive: true });
cpSync(SRC, OUT, { recursive: true });

// 转成 data-docs 的 manifest 形状（source: "ocularis@<sha>"）
const files = (srcManifest.files || []).map((f) => ({
  path: f.path,
  sha256: f.sha256,
  redactions: f.redactions || [],
}));
const commit = String(srcManifest.source?.commit || 'unknown');
const manifest = {
  schema: 1,
  source: `ocularis@${commit.slice(0, 8)}`,
  generatedBy: 'ocularis/tools/export_snapshot.py',
  schema_version: srcManifest.schema_version,
  project: 'ocularis',
  description: '腾讯云 API 3.0 风格票据查验与文档识别平台',
  files,
};
writeFileSync(join(OUT, 'manifest.json'), JSON.stringify(manifest, null, 2) + '\n');
console.log(`imported ocularis snapshot -> ${OUT} (${files.length} files, ${commit.slice(0, 8)})`);
