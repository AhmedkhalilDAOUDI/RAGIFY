import test from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs';

const root = new URL('../', import.meta.url);
const read = path => readFileSync(new URL(path, root), 'utf8');
const HOME = 'variants/book-library-directors-cut/';

test('the home page is Book Library: Director’s Cut, with only its paths and workspace links changed', () => {
  const home = read('index.html');
  const variant = read(`${HOME}index.html`);
  const normalized = home
    .replace(`./${HOME}style.css`, './style.css')
    .replace(`./${HOME}variant.mjs`, './variant.mjs')
    .replace(/\n {2}<!-- Older links[^\n]*\n {2}<script>[^\n]*<\/script>/, '')
    .replace('\n  <link rel="stylesheet" href="./css/demo-banner.css">\n  <script type="module" src="./js/demo-banner.mjs"></script>', '')
    .replaceAll('href="/workspace/"', 'href="/#workspace"');
  assert.equal(normalized, variant);
  assert.match(home, /location\.hash === "#workspace"\) location\.replace\("\/workspace\/"\)/);
});

test('the workspace page keeps the app, its sign-in dialog and its assets', () => {
  const page = read('workspace/index.html');
  assert.match(page, /<body data-page="workspace">/);
  assert.match(page, /href="\.\.\/css\/style\.css"/);
  assert.match(page, /src="\.\.\/js\/main\.mjs"/);
  for (const id of ['workspace', 'auth-dialog', 'auth-form', 'query-form', 'graph-view']) assert.match(page, new RegExp(`id="${id}"`));
  const main = read('js/main.mjs');
  assert.match(main, /else if \(workspacePage\) \$\('auth-dialog'\)\.showModal\(\);/);
});

test('the gallery links every variant folder, and each has a page and a thumbnail', () => {
  const gallery = read('variants/index.html');
  const folders = readdirSync(new URL('variants/', root)).filter(name => name !== 'shots' && statSync(new URL(`variants/${name}`, root)).isDirectory());
  const pairs = [...gallery.matchAll(/\['([a-z-]+)', '[^']+'\]/g)].map(match => match[1]);
  const templates = pairs.slice(0, 6);
  const linked = new Set([...templates.flatMap(slug => [`${slug}-a`, `${slug}-b`]), ...pairs.slice(6), 'infinity-zoom-directors-cut', 'book-library-directors-cut']);
  assert.equal(folders.length, 29);
  assert.deepEqual([...linked].sort(), folders.sort());
  for (const folder of folders) {
    assert.ok(existsSync(new URL(`variants/${folder}/index.html`, root)), folder);
    assert.ok(existsSync(new URL(`variants/shots/${folder}.jpg`, root)), folder);
  }
});

test('variant pages open the workspace through a path the site still serves', () => {
  for (const folder of readdirSync(new URL('variants/', root))) {
    const page = new URL(`variants/${folder}/index.html`, root);
    if (!existsSync(page)) continue;
    for (const [, href] of readFileSync(page, 'utf8').matchAll(/href="(\/[^"]*)"/g)) assert.ok(['/#workspace', '/workspace/', '/'].includes(href), `${folder}: ${href}`);
  }
});
