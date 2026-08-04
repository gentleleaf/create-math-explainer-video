#!/usr/bin/env node
const fs = require('fs');
const path = require('path');

function loadModule(name, override) {
  const candidates = [override, name, path.join(process.cwd(), 'node_modules', name)].filter(Boolean);
  for (const candidate of candidates) {
    try { return require(candidate); } catch (_) {}
  }
  throw new Error(`Cannot load ${name}. Install it or provide its module path through the documented environment variable.`);
}

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}

async function main() {
  const manifestPath = process.argv[2];
  if (!manifestPath) throw new Error('Usage: render_latex.cjs manifest.json');
  const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
  const outDir = path.resolve(path.dirname(manifestPath), manifest.output_dir || 'math');
  fs.mkdirSync(outDir, {recursive:true});

  const katex = loadModule('katex', process.env.KATEX_MODULE);
  const {chromium} = loadModule('playwright', process.env.PLAYWRIGHT_MODULE);
  const katexPackage = process.env.KATEX_MODULE
    ? path.join(process.env.KATEX_MODULE, 'package.json')
    : require.resolve('katex/package.json', {paths:[process.cwd()]});
  const katexRoot = path.dirname(katexPackage);
  const dist = path.join(katexRoot, 'dist');
  let css = fs.readFileSync(path.join(dist, 'katex.min.css'), 'utf8');
  css = css.replaceAll('url(fonts/', `url(file://${path.join(dist, 'fonts')}/`);

  const fontSize = Number(manifest.font_size || 30);
  const browser = await chromium.launch({headless:true, args:['--allow-file-access-from-files']});
  const page = await browser.newPage({viewport:{width:1800,height:700}, deviceScaleFactor:2});
  const results = [];

  for (const item of manifest.items || []) {
    if (!/^[a-zA-Z0-9_-]+$/.test(item.name || '')) throw new Error(`Invalid asset name: ${item.name}`);
    const size = Number(item.font_size || fontSize);
    const color = item.color || '#2B3D40';
    let body;
    if (item.latex !== undefined) {
      body = katex.renderToString(item.latex, {throwOnError:true, displayMode:item.display !== false, strict:false});
    } else if (Array.isArray(item.parts)) {
      body = item.parts.map(part => part.type === 'math'
        ? katex.renderToString(part.value, {throwOnError:true, displayMode:false, strict:false})
        : `<span class="cn">${escapeHtml(part.value)}</span>`).join('');
    } else {
      throw new Error(`Asset ${item.name} needs latex or parts`);
    }
    const html = `<style>${css}html,body{margin:0;padding:0;background:transparent}#asset{display:inline-block;white-space:nowrap;padding:10px 14px;color:${color};font-size:${size}px;line-height:1.45}.cn{font-family:'STSong','Songti SC',serif;font-weight:400}.katex{font-size:1em}</style><div id="asset">${body}</div>`;
    await page.setContent(html);
    const output = path.join(outDir, `${item.name}.png`);
    await page.locator('#asset').screenshot({path:output, omitBackground:true});
    results.push({name:item.name, output});
  }
  await browser.close();
  process.stdout.write(JSON.stringify({output_dir:outDir, assets:results}, null, 2));
}

main().catch(error => { console.error(error.stack || error); process.exit(1); });
